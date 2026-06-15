"""Five SPARQL queries against fixtures/mini_kg.ttl.

Each function returns a SPARQL query string. The autograder parses the
fixture into an `rdflib.Graph` and runs your query against it.
"""


def q1():
    """Q1 — Return all (book, title) pairs."""
    return """
PREFIX : <http://example.org/library/>

SELECT ?book ?title
WHERE {
  ?book a :Book ;
        :title ?title .
}
"""


def q2():
    """Q2 — Return books published after 2010."""
    return """
PREFIX : <http://example.org/library/>

SELECT ?book ?year
WHERE {
  ?book a :Book ;
        :year ?year .
  FILTER (?year > 2010)
}
"""


def q3():
    """Q3 — Return all (book, author_name) pairs."""
    return """
PREFIX : <http://example.org/library/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?book ?author_name
WHERE {
  ?book a :Book ;
        :author ?author .
  ?author rdfs:label ?author_name .
}
"""


def q4():
    """Q4 — Return all books and optional topic."""
    return """
PREFIX : <http://example.org/library/>

SELECT ?book ?topic
WHERE {
  ?book a :Book .
  OPTIONAL {
    ?book :topic ?topic .
  }
}
"""


def q5():
    """Q5 — Return TRUE if any book has more than one author."""
    return """
PREFIX : <http://example.org/library/>

ASK
WHERE {
  ?book a :Book ;
        :author ?a1 ;
        :author ?a2 .
  FILTER (?a1 != ?a2)
}
"""