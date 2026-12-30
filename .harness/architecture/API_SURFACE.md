# API SURFACE

> Optional by archetype (`ARCHETYPES.md`): applies when the project exposes an API/CLI
> contract. An Airflow or infra repo with no served API may mark this "N/A."

- **Data**: `https://raw.githubusercontent.com/nimatrazmjo/learning-resources/main/resources.json`, read by
  nimat.dev. Removing or renaming a field, or changing its type, breaks the site: change nimat.dev first.
- **CLI**: `python3 scripts/build_readme.py [--check | --links]`; exit 0 is ok, errors on stderr.
