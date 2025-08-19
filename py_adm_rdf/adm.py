from pathlib import Path
from rdflib.namespace import DefinedNamespace
from rdflib import URIRef
from .ontology_reader import OntologyReader

# Absoluten Pfad zum aktuellen Skript-Verzeichnis bestimmen
current_dir = Path(__file__).parent

# TTL-Datei im gleichen Verzeichnis finden
ontology_file = current_dir / "adm.ttl"
ontology = OntologyReader(str(ontology_file))


class ADM(DefinedNamespace):

    _NS = ontology.get_namespace()

    Decision: URIRef = ontology.get_class('#Decision')
    Option: URIRef = ontology.get_class('#Option')

    hasOption: URIRef = ontology.get_object_property('#hasOption')
    selectedOption: URIRef = ontology.get_object_property('#selectedOption')
    hasRationale: URIRef = ontology.get_object_property('#hasRationale')

    decisionText: URIRef = ontology.get_datatype_property('#decisionText')
    decisionState: URIRef = ontology.get_datatype_property('#decisionState')
    optionText: URIRef = ontology.get_datatype_property('#optionText')
