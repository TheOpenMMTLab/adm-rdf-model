from rdflib import Graph, Namespace, RDF, RDFS, OWL, URIRef, DCTERMS, Literal, XSD
import tomllib

with open("pyproject.toml", "rb") as f:
    pyproject_data = tomllib.load(f)


KEY = "adm"

# Definition des NameNSraums
NS = Namespace(f"http://frittenburger.de/ontology/{KEY}#")

# Erstellung des Graphen
g = Graph()
g.namespace_manager.bind(KEY, NS)

# Ontology
ontology = URIRef(f"https://gitlab.hpi.de/dfriedenberger/{KEY}")
g.add((ontology, RDF.type, OWL.Ontology))
g.add((ontology, DCTERMS.title, Literal("SysML Ontology")))
g.add((ontology, DCTERMS.description, Literal("A rdf Ontology for ADM model.", lang='en')))

g.add((ontology, OWL.versionInfo, Literal(pyproject_data['tool']['poetry']['version'])))
g.add((ontology, DCTERMS.creator, Literal("Dirk Friedenberger")))
g.add((ontology, DCTERMS.creator, URIRef("https://www.researchgate.net/profile/Dirk_Friedenberger")))
g.add((ontology, DCTERMS.identifier, Literal(NS)))

# concepts

# UseCases
g.add((NS.Decision, RDF.type, OWL.Class))
g.add((NS.Decision, RDFS.label, Literal("A decision.", lang='en')))

g.add((NS.decisionText, RDF.type, OWL.DatatypeProperty))
g.add((NS.decisionText, RDFS.domain, NS.Decision))
g.add((NS.decisionText, RDFS.range, XSD.string))

g.add((NS.decisionState, RDF.type, OWL.DatatypeProperty))
g.add((NS.decisionState, RDFS.domain, NS.Decision))
g.add((NS.decisionState, RDFS.range, XSD.string))


g.add((NS.Option, RDF.type, OWL.Class))
g.add((NS.Option, RDFS.label, Literal("An option to a decision.", lang='en')))

g.add((NS.optionText, RDF.type, OWL.DatatypeProperty))
g.add((NS.optionText, RDFS.domain, NS.Option))
g.add((NS.optionText, RDFS.range, XSD.string))

# relations
g.add((NS.hasOption, RDF.type, OWL.ObjectProperty))
g.add((NS.hasOption, RDFS.domain, NS.Decision))
g.add((NS.hasOption, RDFS.range, NS.Option))
g.add((NS.hasOption, RDFS.label, Literal("An option for decision", lang='en')))

g.add((NS.selectedOption, RDF.type, OWL.ObjectProperty))
g.add((NS.selectedOption, RDFS.domain, NS.Decision))
g.add((NS.selectedOption, RDFS.range, NS.Option))
g.add((NS.selectedOption, RDFS.label, Literal("The selected Option", lang='en')))

g.add((NS.hasRationale, RDF.type, OWL.ObjectProperty))
g.add((NS.hasRationale, RDFS.domain, NS.Decision))
g.add((NS.hasRationale, RDFS.range, OWL.Thing))
g.add((NS.hasRationale, RDFS.label, Literal("The rationale for the decision.", lang='en')))

# Serialisierung der Ontologie in RDF/XML-Syntax
g.serialize(destination=f"py_adm_rdf/{KEY}.ttl", format='turtle')
