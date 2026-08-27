-- =============================================================
-- Plataforma de senderismo — Panamá
-- Fase 0: esquema inicial completo
--
-- Se crean TODAS las tablas, incluidas las de capas que no se
-- construyen hasta el mes seis. Crear tablas es barato; cambiar
-- el modelo con datos y usuarios encima, no.
--
-- Postgres 15+ con PostGIS (Supabase lo trae).
-- =============================================================

create extension if not exists postgis;
create extension if not exists pgcrypto;

-- =============================================================
-- TIPOS
-- =============================================================

-- Origen permitido de cualquier coordenada del sistema.
--
-- Google NO aparece aquí a propósito. Sus términos permiten
-- cachear lat/lng por un máximo de 30 días consecutivos; sólo
-- el place_id está exento y puede guardarse indefinidamente.
-- Un catálogo de senderos guarda geometría para siempre, así
-- que la restricción vive en el tipo y no en la memoria de
-- quien escriba el próximo INSERT.
create type origen_geo as enum (
  'medicion_propia',   -- GPX grabado caminando
  'openstreetmap',     -- Overpass, licencia ODbL, requiere atribución
  'aporte_usuario'     -- track subido por la comunidad
);

create type dificultad as enum ('facil', 'moderado', 'exigente', 'severo');

create type estado_salida as enum (
  'borrador', 'publicada', 'llena', 'en_curso',
  'completada', 'cancelada'
);

create type asistencia as enum ('invitado', 'confirmado', 'declinado', 'fue', 'no_fue');

create type categoria_visitante as enum (
  'nacional_residente',  -- mayores de 12
  'menor_12',
  'jubilado_tercera_edad',
  'extranjero_no_residente'
);

create type clase_regla as enum ('prohibicion', 'requisito', 'recomendacion');

create type estado_reporte as enum ('pendiente', 'aprobado', 'rechazado');

-- =============================================================
-- NÚCLEO
-- =============================================================

create table persona (
  id              uuid primary key default gen_random_uuid(),
  nombre          text not null,
  handle          text unique not null,
  email           text unique,
  avatar_url      text,
  contacto_emergencia_nombre    text,
  contacto_emergencia_telefono  text,
  creado_en       timestamptz not null default now()
);

create table area_protegida (
  id              uuid primary key default gen_random_uuid(),
  nombre          text not null,
  autoridad       text not null default 'MiAmbiente',
  requiere_pago             boolean not null default true,
  requiere_registro_previo  boolean not null default false,
  requiere_descargo         boolean not null default true,
  url_reserva     text,
  creado_en       timestamptz not null default now()
);

comment on column area_protegida.requiere_descargo is
  'Resolución DM-0173-2026 (G.O. 4-may-2026) exige descargo de '
  'responsabilidad firmado antes de iniciar la actividad.';

create table sendero (
  id                uuid primary key default gen_random_uuid(),
  slug              text unique not null,
  nombre            text not null,
  area_protegida_id uuid references area_protegida(id),
  provincia         text not null,
  distancia_km          numeric(6,2),
  desnivel_m            integer,
  duracion_minutos      integer,
  nivel                 dificultad,
  tiene_agua            boolean,
  tiene_cascada         boolean,
  apto_ninos            boolean,
  publicado         boolean not null default false,
  verificado_en     date,
  verificado_por    uuid references persona(id),
  creado_en         timestamptz not null default now()
);

-- Un sendero no se publica sin que alguien haya puesto la cara.
alter table sendero add constraint sendero_publicado_verificado
  check (not publicado or (verificado_en is not null and verificado_por is not null));

-- Procedencia por campo: cada dato sabe quién lo puso y cuándo.
-- Es lo que evita que el catálogo se pudra sin que nadie lo note.
create table sendero_campo (
  id            uuid primary key default gen_random_uuid(),
  sendero_id    uuid not null references sendero(id) on delete cascade,
  campo         text not null,
  valor         text not null,
  fuente        text,
  autor_id      uuid references persona(id),
  vigente_desde date not null default current_date,
  vigente_hasta date,
  creado_en     timestamptz not null default now()
);

create unique index sendero_campo_vigente
  on sendero_campo (sendero_id, campo)
  where vigente_hasta is null;

create table sendero_geometria (
  id          uuid primary key default gen_random_uuid(),
  sendero_id  uuid not null references sendero(id) on delete cascade,
  trazado     geography(linestring, 4326) not null,
  origen      origen_geo not null,
  atribucion  text,
  medido_en   date,
  creado_en   timestamptz not null default now()
);

-- ODbL obliga a atribuir cuando el trazado viene de OSM.
alter table sendero_geometria add constraint geometria_atribuye_osm
  check (origen <> 'openstreetmap' or atribucion is not null);

create table sendero_acceso (
  id            uuid primary key default gen_random_uuid(),
  sendero_id    uuid not null references sendero(id) on delete cascade,
  nombre        text not null,
  punto         geography(point, 4326) not null,
  origen        origen_geo not null,
  -- place_id de Google: exento del límite de 30 días, se guarda.
  -- El punto de arriba es SIEMPRE medición propia u OSM, nunca
  -- la coordenada que devolvió Google.
  google_place_id  text,
  foto_url      text,
  notas_acceso  text,
  creado_en     timestamptz not null default now()
);

comment on column sendero_acceso.punto is
  'Coordenada propia. Alimenta los enlaces profundos a Google Maps '
  'y Waze, que no consumen API ni tienen restricción de términos.';

create table salida (
  id                uuid primary key default gen_random_uuid(),
  sendero_id        uuid not null references sendero(id),
  organizador_id    uuid not null references persona(id),
  titulo            text,
  inicia_en         timestamptz not null,
  punto_encuentro   text not null,
  punto_encuentro_geo geography(point, 4326),
  cupo              integer check (cupo is null or cupo > 0),
  estado            estado_salida not null default 'borrador',
  token_publico     text unique not null default encode(gen_random_bytes(9), 'hex'),
  creado_en         timestamptz not null default now()
);

create index salida_por_fecha on salida (inicia_en desc) where estado = 'publicada';

create table salida_persona (
  salida_id     uuid not null references salida(id) on delete cascade,
  persona_id    uuid not null references persona(id) on delete cascade,
  estado        asistencia not null default 'invitado',
  invitado_por  uuid references persona(id),
  respondido_en timestamptz,
  primary key (salida_id, persona_id)
);

create table registro (
  id            uuid primary key default gen_random_uuid(),
  -- Generado en cliente para que escribir no dependa de la red:
  -- en el sendero no hay señal y es justo donde se crean los datos.
  cliente_id    uuid unique not null,
  salida_id     uuid references salida(id) on delete set null,
  persona_id    uuid not null references persona(id) on delete cascade,
  inicio        timestamptz not null,
  fin           timestamptz,
  distancia_km  numeric(6,2),
  desnivel_m    integer,
  notas         text,
  sincronizado_en timestamptz not null default now(),
  check (fin is null or fin > inicio)
);

create index registro_por_persona on registro (persona_id, inicio desc);

-- =============================================================
-- CUMPLIMIENTO
-- Un dato regulatorio sin fecha de vigencia es un pasivo.
-- =============================================================

create table tarifa (
  id                uuid primary key default gen_random_uuid(),
  area_protegida_id uuid not null references area_protegida(id) on delete cascade,
  categoria         categoria_visitante not null,
  monto_balboas     numeric(6,2) not null check (monto_balboas >= 0),
  fuente            text not null,
  vigente_desde     date not null,
  vigente_hasta     date
);

create table regla (
  id                uuid primary key default gen_random_uuid(),
  area_protegida_id uuid references area_protegida(id) on delete cascade,
  sendero_id        uuid references sendero(id) on delete cascade,
  clase             clase_regla not null,
  texto             text not null,
  resolucion        text,
  vigente_desde     date not null,
  vigente_hasta     date,
  -- La regla cuelga del área o del sendero, no de ambos ni de ninguno.
  check (num_nonnulls(area_protegida_id, sendero_id) = 1)
);

create table requisito_salida (
  id          uuid primary key default gen_random_uuid(),
  salida_id   uuid not null references salida(id) on delete cascade,
  texto       text not null,
  obligatorio boolean not null default true,
  regla_id    uuid references regla(id)
);

-- =============================================================
-- SOCIAL
-- =============================================================

create table grupo (
  id          uuid primary key default gen_random_uuid(),
  nombre      text not null,
  creador_id  uuid not null references persona(id),
  creado_en   timestamptz not null default now()
);

create table grupo_persona (
  grupo_id   uuid not null references grupo(id) on delete cascade,
  persona_id uuid not null references persona(id) on delete cascade,
  primary key (grupo_id, persona_id)
);

create table mensaje (
  id          uuid primary key default gen_random_uuid(),
  salida_id   uuid references salida(id) on delete cascade,
  grupo_id    uuid references grupo(id) on delete cascade,
  sendero_id  uuid references sendero(id) on delete cascade,
  autor_id    uuid not null references persona(id),
  texto       text not null,
  creado_en   timestamptz not null default now(),
  check (num_nonnulls(salida_id, grupo_id, sendero_id) = 1)
);

create table media (
  id          uuid primary key default gen_random_uuid(),
  cliente_id  uuid unique not null,
  registro_id uuid references registro(id) on delete cascade,
  salida_id   uuid references salida(id) on delete cascade,
  autor_id    uuid not null references persona(id),
  ruta        text not null,
  tomada_en   timestamptz,
  creado_en   timestamptz not null default now(),
  check (num_nonnulls(registro_id, salida_id) >= 1)
);

-- El bucle que mantiene vivo el catálogo: la comunidad corrige,
-- tú apruebas, y la corrección aprobada escribe sendero_campo.
create table reporte (
  id            uuid primary key default gen_random_uuid(),
  sendero_id    uuid not null references sendero(id) on delete cascade,
  campo         text,
  valor_propuesto text not null,
  comentario    text,
  autor_id      uuid not null references persona(id),
  estado        estado_reporte not null default 'pendiente',
  resuelto_por  uuid references persona(id),
  resuelto_en   timestamptz,
  creado_en     timestamptz not null default now()
);

create index reporte_pendientes on reporte (creado_en) where estado = 'pendiente';

-- =============================================================
-- PROGRESO — configuración, no estado
--
-- Nada de lo derivable se guarda. Badges, estadísticas y nivel
-- de mascota salen de calcularLogros(registros), función pura.
-- Agregar el logro 47 en el mes 14 es un INSERT aquí.
-- =============================================================

create table logro_def (
  id          text primary key,
  nombre      text not null,
  descripcion text not null,
  -- Regla declarativa evaluada por packages/dominio.
  -- Ej: {"tipo":"senderos_distintos","minimo":10}
  regla       jsonb not null,
  icono       text,
  activo      boolean not null default true
);

create table mascota (
  persona_id  uuid primary key references persona(id) on delete cascade,
  nombre      text not null,
  apariencia  jsonb not null default '{}'::jsonb,
  creado_en   timestamptz not null default now()
);

create table canje (
  id          uuid primary key default gen_random_uuid(),
  persona_id  uuid not null references persona(id) on delete cascade,
  item        text not null,
  logro_id    text references logro_def(id),
  creado_en   timestamptz not null default now()
);

-- =============================================================
-- CAMPO
-- =============================================================

-- La reformulación honesta de la idea del SOS: se decide todo
-- ANTES de salir, así que funciona sin cobertura celular.
-- No promete rescate; avisa a un humano que ya sabía del plan.
create table plan_en_tierra (
  id                uuid primary key default gen_random_uuid(),
  salida_id         uuid not null references salida(id) on delete cascade,
  contacto_nombre   text not null,
  contacto_telefono text not null,
  retorno_esperado  timestamptz not null,
  marcado_volvio_en timestamptz,
  alerta_enviada_en timestamptz
);

create index plan_vencidos on plan_en_tierra (retorno_esperado)
  where marcado_volvio_en is null and alerta_enviada_en is null;

create table track_punto (
  registro_id uuid not null references registro(id) on delete cascade,
  momento     timestamptz not null,
  punto       geography(point, 4326) not null,
  altitud_m   real,
  primary key (registro_id, momento)
);

-- =============================================================
-- SERVICIOS
-- =============================================================

-- Listar a un guía es avalarlo. Sin verificación no se publica.
create table guia (
  id            uuid primary key default gen_random_uuid(),
  nombre        text not null,
  telefono      text,
  zonas         text[],
  verificado_en date,
  verificado_por uuid references persona(id),
  respaldo      text,
  publicado     boolean not null default false
);

alter table guia add constraint guia_publicado_verificado
  check (not publicado or (verificado_en is not null and respaldo is not null));

create table lista_carga (
  id          uuid primary key default gen_random_uuid(),
  salida_id   uuid not null references salida(id) on delete cascade,
  items       jsonb not null default '[]'::jsonb,
  personas    integer not null check (personas > 0),
  peso_total_kg numeric(6,2),
  creado_en   timestamptz not null default now()
);

-- =============================================================
-- ÍNDICES GEOESPACIALES
-- Habilitan "senderos cerca de mí" sin servicio aparte.
-- =============================================================

create index sendero_geometria_gix on sendero_geometria using gist (trazado);
create index sendero_acceso_gix    on sendero_acceso    using gist (punto);
create index track_punto_gix       on track_punto       using gist (punto);

-- =============================================================
-- SIGUIENTE PASO
--
-- 002_rls.sql — políticas de acceso por fila. Regla base:
--   · ver una salida por su token público NO requiere cuenta
--   · participar, comentar y subir fotos SÍ
--   · sólo el organizador edita su salida
--   · sólo curadores aprueban reportes y publican senderos
-- =============================================================
