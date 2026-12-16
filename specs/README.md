# Especificaciones de Check&Fit

Esta carpeta reúne las especificaciones de cuatro funcionalidades reales de Check&Fit,
escritas antes de programarlas (desarrollo guiado por especificaciones).
Dos siguen el formato de **OpenSpec** y dos el de **GitHub Spec Kit**.

Todas parten del código que existe hoy en el repositorio: la aplicación Django 5.2 de
`Check&Fit/checkfit/` con sus apps `core` (usuarios, entrenadores, rutinas, ejercicios y
registros de entreno), `billing` (clientes, facturas y cobros) y `common` (portada y panel).

> Nota: el README principal habla de React, FastAPI y Supabase como stack objetivo, pero el
> código que hay ahora mismo es Django. Las specs describen el código real para que se puedan
> comprobar contra él.

## Estructura

```
specs/
├── README.md                         ← este archivo
├── openspec/                         ← 2 especificaciones con OpenSpec
│   ├── project.md                    ← contexto del proyecto para el asistente
│   ├── specs/                        ← lo que YA existe (fuente de verdad)
│   │   ├── registro-entrenos/spec.md
│   │   └── facturacion/spec.md
│   └── changes/                      ← lo que se PROPONE cambiar
│       ├── add-registro-progreso-cliente/
│       │   ├── proposal.md
│       │   ├── design.md
│       │   ├── tasks.md
│       │   └── specs/registro-entrenos/spec.md   ← delta (ADDED/MODIFIED)
│       └── add-crud-facturacion/
│           ├── proposal.md
│           ├── tasks.md
│           └── specs/facturacion/spec.md         ← delta (ADDED/MODIFIED)
└── speckit/                          ← 2 especificaciones con GitHub Spec Kit
    ├── constitution.md               ← principios del proyecto
    ├── 001-login-registro-roles/
    │   ├── spec.md                   ← qué y por qué
    │   ├── plan.md                   ← decisiones técnicas
    │   └── tasks.md                  ← lista de tareas
    └── 002-notificaciones-rutina/
        ├── spec.md
        ├── plan.md
        └── tasks.md
```

## Qué hay en cada parte

### OpenSpec (`openspec/`)

OpenSpec separa lo que ya existe (`specs/`) de lo que se propone cambiar (`changes/`).
Cada cambio lleva una propuesta, sus tareas y un *delta* con los requisitos que se añaden o
modifican. Al terminar el cambio se archiva y el delta se fusiona en `specs/`.

| Spec | Funcionalidad | Por qué OpenSpec |
|------|---------------|------------------|
| `registro-entrenos` | El cliente registra su progreso (peso y repeticiones por ejercicio) y lo consulta. | El modelo `RegistroEntreno` y sus vistas de listado/detalle ya existen; el cambio añade el alta desde la web y las validaciones. |
| `facturacion` | CRUD completo de clientes, facturas y cobros. | `billing/views.py` ya tiene `CreateView`/`UpdateView` a medio hacer, sin URLs ni plantilla ni borrado. Es un cambio sobre código existente. |

### GitHub Spec Kit (`speckit/`)

Spec Kit trabaja por fases: *constitution* → *specify* → *plan* → *tasks* → implementar.
Cada funcionalidad tiene una carpeta numerada con su `spec.md`, `plan.md` y `tasks.md`.

| Spec | Funcionalidad | Por qué Spec Kit |
|------|---------------|------------------|
| `001-login-registro-roles` | Inicio de sesión, registro y permisos por rol (administrador, entrenador, cliente). | Hoy no hay autenticación en la web: se diseña desde cero y afecta a toda la aplicación, así que conviene pasar por todas las fases. |
| `002-notificaciones-rutina` | Aviso diario dentro de la web con la rutina que toca ("hoy toca pecho"). | Es una funcionalidad nueva (modelo, tarea programada y vista) que no existe en el código. |

## Contenido mínimo de cada spec

Todas cubren los cuatro apartados obligatorios:

| Apartado | OpenSpec | Spec Kit |
|----------|----------|----------|
| Objetivo y contexto | `proposal.md` (Why) y `Purpose` de la spec | `spec.md` (introducción e historias de usuario) |
| Requisitos y criterios de aceptación | `### Requirement` + `#### Scenario` (WHEN/THEN) | `Functional Requirements` + escenarios Given/When/Then + `Success Criteria` |
| Casos límite y errores | Escenarios de error en el delta | Sección `Edge Cases` |
| Decisiones técnicas o tareas | `design.md` y `tasks.md` | `plan.md` y `tasks.md` |

## Comparación personal

**OpenSpec** me ha resultado más ligero. Para algo que ya está en el código, como la
facturación o el registro de entrenos, basta con describir cómo funciona hoy y escribir solo
la diferencia (lo que se añade o cambia). El formato `Requirement` + `Scenario` obliga a que
cada requisito tenga al menos un caso comprobable, y separar `specs/` de `changes/` deja claro
qué está hecho y qué está pendiente.

**Spec Kit** es más completo, pero también más pesado. Empezar por una *constitution* con los
principios del proyecto y separar el **qué** (`spec.md`) del **cómo** (`plan.md`) ayuda mucho
cuando la funcionalidad parte de cero y toca muchas partes, como el login por roles. Para un
cambio pequeño sería demasiado.

**Mi criterio**: OpenSpec para cambios sobre código que ya existe y Spec Kit para
funcionalidades nuevas o transversales. En los dos casos la spec es Markdown dentro del
repositorio y se revisa en Git igual que el código.

## Fuentes

- OpenSpec: repositorio `Fission-AI/OpenSpec` y <https://openspec.dev>
- GitHub Spec Kit: repositorio `github/spec-kit` y su guía de inicio rápido

Los archivos siguen la estructura que generan las herramientas (`openspec/` y
`.specify/` + `specs/###-feature/`), agrupados dentro de esta carpeta `specs/` como pide la
práctica.
