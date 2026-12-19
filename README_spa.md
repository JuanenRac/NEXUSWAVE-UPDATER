<p align="center">
  <img src="images/NEXUSWAVE_BANNER.svg" alt="NEXUSWAVE-UPDATER banner" width="100%">
</p>

# NEXUSWAVE-UPDATER

<p align="center">
  <a href="README.md">English</a> |
  <b>Español</b> |
  <a href="README_deu.md">Deutsch</a> |
  <a href="README_fra.md">Français</a> |
  <a href="README_ita.md">Italiano</a> |
  <a href="README_jpn.md">日本語</a> |
  <a href="README_zho.md">简体中文</a> |
  <a href="README_por.md">Português</a>
</p>

### Instala y actualiza NEXUSWAVE en un ordenador

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL--3.0--or--later-0284c7.svg" alt="License">
  <img src="https://img.shields.io/badge/Version-0.0.1-1d4ed8.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-scaffolding-94a3b8.svg" alt="Maturity">
</p>

---

**Dónde está:** versión 0.0.1. El motor de actualización, la línea de comandos y las ventanas solo se han probado con pruebas automáticas. Ningún repositorio de la familia tiene releases y no hay clave de releases configurada. Nada se ha probado en hardware real.

## Resumen

NEXUSWAVE es una plataforma modular de nodos, subsistemas y herramientas para generar, procesar, distribuir, supervisar y controlar radiodifusión FM analógica. Trabaja con MPX en banda base; no genera ni amplifica RF.

Busca, instala y actualiza los repositorios de NEXUSWAVE un proyecto cada vez, desde la línea de comandos o una ventana en ocho idiomas. Compila cada versión candidata en una carpeta aparte antes de ponerla en su sitio. Ningún repositorio tiene todavía releases y no hay clave de releases configurada, así que el canal por defecto no instala nada.

## Estado del proyecto

🟢 Hecho y verificado · 🟡 Funciona, con límites conocidos · 🟠 Hecho en parte o sin verificar · 🔴 Sin hacer

| Área | Estado | Qué significa aquí |
|---|---|---|
| Software | 🟠 | Escrito; solo probado con pruebas automáticas. |
| Pruebas | 🟠 | Repositorios temporales y respuestas simuladas; no se ha instalado ninguna release de la familia. |
| Hardware | 🔴 | Nada ha funcionado en hardware real. |
| Documentación | 🟠 | Ocho README y primeras notas; crecerá con el código. |

## Qué hace

- Descubrimiento por el manifiesto de cada repositorio y comparación de versiones
- Comprobación de firmas y SHA-256, instalación por etapas, copias y vuelta atrás
- Releases de la familia, cuando haya clave de releases

## Arquitectura

<p align="center">
  <img src="images/architecture.svg" alt="NEXUSWAVE-UPDATER - Arquitectura" width="100%">
</p>

Partes principales: Discovery, Verification, Staged install, Command line and window.

## Estructura del repositorio

<p align="center">
  <img src="images/repository-structure.svg" alt="NEXUSWAVE-UPDATER - Estructura del repositorio" width="100%">
</p>

## Primeros pasos

Clona el repositorio y ejecuta la comprobación y las pruebas (Python 3.11 o superior; el resto de herramientas depende del lenguaje del repositorio):

```bash
git clone https://github.com/JuanenRac/NEXUSWAVE-UPDATER.git
cd NEXUSWAVE-UPDATER
python tools/nexuswave_ci_validate.py
python -m pip install -e ".[dev]"
python -m pytest tests -q
python -m nexuswave_updater --cli status
```

## Reglas básicas

- Nada de aquí está validado en hardware real; los resultados proceden de documentos, pruebas o simuladores.
- Las protecciones críticas son físicas o de un controlador independiente; ningún rol ni comando las anula y cada nodo conserva autonomía local.
- En el banco, usa carga ficticia o ninguna etapa de RF y cumple la ley de tu país.

## Repositorios relacionados

[NEXUSWAVE-TOOLS](https://github.com/JuanenRac/NEXUSWAVE-TOOLS) · [NEXUSWAVE-DOCS](https://github.com/JuanenRac/NEXUSWAVE-DOCS) · [NEXUSWAVE-CORE](https://github.com/JuanenRac/NEXUSWAVE-CORE) · [NEXUSWAVE-API](https://github.com/JuanenRac/NEXUSWAVE-API)

## Licencia

GPL-3.0-or-later. Ver [LICENSE](LICENSE). Revisa las licencias del código de terceros antes de reutilizarlo.
