
# py-adm-rdf

A Python library providing RDF ontology definitions for Architectural Decision Modeling (ADM). This library contains a generated TTL (Turtle) file with ADM ontology definitions and provides a convenient Python interface to access the ontology classes and properties.


## Ontology Visualization

You can visualize the ontology (TTL file) with [WebVOWL](https://service.tib.eu/webvowl/).



## Installation

```bash
pip install py_adm_rdf
```


## Usage

```python
from py_adm_rdf import ADM
from rdflib import URIRef, Graph, RDF

g = Graph()
g.bind("adm", ADM._NS)
g.add((URIRef("http://example.org#decision1"), RDF.type, ADM.Decision))
g.add((URIRef("http://example.org#option1"), RDF.type, ADM.Option))
g.add((URIRef("http://example.org#decision1"), ADM.hasOption, URIRef("http://example.org#option1")))
```


## Development

### Regenerating the Ontology

If you need to recreate the TTL file:

```bash
python create_adm_ontology.py
```


### Testing

Run the test script to verify everything works:

```bash
python -m pytest tests/
```

### Building the Package

```bash
poetry build
```

### Publish the Package
```bash
poetry publish --username __token__ --password <TOKEN>
```


## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

Please make sure to update tests as appropriate.

## License

[MIT](https://choosealicense.com/licenses/mit/)