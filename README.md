# eval-leakage-graph

## Français

Repérer les composantes de données qui contaminent un découpage d’évaluation.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m eval_leakage_graph examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Audite un découpage existant par empreintes identiques et lignées confirmées, puis produit les chemins courts qui relient deux splits. Les liens proposés ne contaminent pas automatiquement le graphe validé.

### Limites

Empreintes et lignées déclarées ; ne recalcule pas les fichiers et ne détecte pas les paraphrases cachées. Distinct du découpage temporel : constate un découpage fourni sans le modifier.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Find data components contaminating an evaluation split.

Synthetic data; no network access or secret required.

```sh
python -m eval_leakage_graph examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Audits an existing split through equal hashes and confirmed lineages, producing short paths connecting splits. Proposed links do not automatically contaminate the confirmed graph.

### Limits

Declared hashes and lineages; does not rehash files or discover hidden paraphrases. Unlike temporal splitting, audits a supplied split without modifying it.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Encontrar componentes de datos que contaminan una división de evaluación.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m eval_leakage_graph examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Audita una división existente con huellas iguales y linajes confirmados y produce caminos cortos entre splits. Enlaces propuestos no contaminan automáticamente el grafo confirmado.

### Límites

Huellas y linajes declarados; no recalcula archivos ni descubre paráfrasis ocultas. A diferencia de división temporal, audita un split dado sin modificarlo.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://github.com/gbesse/temporal-leakage-split
- https://slsa.dev/spec/v1.2/provenance


## Mise à jour / Update / Actualización

Le rapport conserve toutes les composantes et borne à 200 les chemins témoins, avec décompte des couples omis.

Bound the number of split-pair witness paths to 200. The report retains every component and counts omitted pairs.

Limitar a 200 las rutas testigo entre pares de particiones. El informe conserva todos los componentes y cuenta los pares omitidos.
