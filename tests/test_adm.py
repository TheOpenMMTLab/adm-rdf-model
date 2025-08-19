from py_adm_rdf import ADM
from rdflib import URIRef, Graph, RDF


def test_namespace_exists():
    """Test that the ADM namespace is properly defined."""
    assert ADM._NS is not None
    assert str(ADM._NS).startswith("http://")


def test_classes_exist():
    """Test that all expected classes are defined."""
    assert isinstance(ADM.Decision, URIRef)
    assert isinstance(ADM.Option, URIRef)


def test_object_properties_exist():
    """Test that all expected object properties are defined."""
    assert isinstance(ADM.hasOption, URIRef)
    assert isinstance(ADM.selectedOption, URIRef)
    assert isinstance(ADM.hasRationale, URIRef)


def test_datatype_properties_exist():
    """Test that all expected datatype properties are defined."""
    assert isinstance(ADM.decisionText, URIRef)
    assert isinstance(ADM.decisionState, URIRef)
    assert isinstance(ADM.optionText, URIRef)


def test_workflow():
    g = Graph()
    g.bind("adm", ADM._NS)
    g.add((URIRef("http://example.org#decision_x"), RDF.type, ADM.Decision))

    assert (URIRef("http://example.org#decision_x"), RDF.type, ADM.Decision) in g
