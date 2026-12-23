"""Holder names as the site shows them (brand book, Paul's pick, 19 Dec 2026: short names, "The Met").

data/works.js keeps the holder's full name with its city, as each round recorded it. build_pages.py shows
the short name everywhere a visitor sees it (site.js, work pages, letters). A holder not listed here keeps
its recorded name. Keep the city where the name alone could mean two places (National Gallery, London;
National Museum, Oslo; National Portrait Gallery, Washington).
"""
import re

SHORT = {
    'The Metropolitan Museum of Art, New York': 'The Met',
    'The Metropolitan Museum of Art': 'The Met',
    'Metropolitan Museum of Art': 'The Met',
    'Metropolitan Museum of Art, New York': 'The Met',
    'National Gallery of Art, Washington': 'National Gallery of Art',
    'J. Paul Getty Museum, Los Angeles': 'The Getty',
    'J. Paul Getty Museum': 'The Getty',
    'Rijksmuseum, Amsterdam': 'Rijksmuseum',
    'Städel Museum, Frankfurt am Main': 'Städel Museum',
    'Cooper Hewitt, Smithsonian Design Museum, New York': 'Cooper Hewitt',
    'Smithsonian American Art Museum, Washington': 'Smithsonian American Art Museum',
    'National Museum of Asian Art, Smithsonian Institution, Washington': 'National Museum of Asian Art',
    'National Museum of Asian Art (Freer Gallery of Art), Washington': 'National Museum of Asian Art',
    'National Museum of Asian Art (Freer Gallery of Art and Arthur M. Sackler Gallery), Smithsonian Institution, Washington': 'National Museum of Asian Art',
    'Yale University Art Gallery, New Haven': 'Yale University Art Gallery',
    'Yale Center for British Art, New Haven': 'Yale Center for British Art',
    'Library of Congress, Prints and Photographs Division, Washington': 'Library of Congress',
    'Library of Congress, Prints and Photographs Division': 'Library of Congress',
    'Library of Congress, Geography and Map Division': 'Library of Congress',
    'Library of Congress, Washington': 'Library of Congress',
    'Walters Art Museum, Baltimore': 'Walters Art Museum',
    'SMK – Copenhagen': 'SMK',
    'RISD Museum, Providence': 'RISD Museum',
    'Belvedere, Vienna': 'Belvedere',
    'Alte Pinakothek, Munich (Bayerische Staatsgemäldesammlungen)': 'Alte Pinakothek',
    'Neue Pinakothek, Munich (Bayerische Staatsgemäldesammlungen)': 'Neue Pinakothek',
    'Sammlung Moderne Kunst in der Pinakothek der Moderne, Munich (Bayerische Staatsgemäldesammlungen)': 'Pinakothek der Moderne',
    'Nationalmuseum, Stockholm': 'Nationalmuseum',
    'Slovak National Gallery, Bratislava': 'Slovak National Gallery',
    'Barnes Foundation, Philadelphia': 'Barnes Foundation',
    'Hirshhorn Museum and Sculpture Garden, Washington': 'Hirshhorn Museum',
    'National Museum of American History, Smithsonian Institution, Washington': 'National Museum of American History',
    'National Portrait Gallery, Smithsonian Institution, Washington': 'National Portrait Gallery, Washington',
    'National Museum of African American History and Culture, Smithsonian Institution, Washington': 'National Museum of African American History and Culture',
    'National Air and Space Museum, Smithsonian Institution, Washington': 'National Air and Space Museum',
    'National Museum of African Art, Washington': 'National Museum of African Art',
    'Musée Carnavalet – Histoire de Paris': 'Musée Carnavalet',
    'Petit Palais – Musée des Beaux-Arts de la Ville de Paris': 'Petit Palais',
    'Palais Galliera – Musée de la Mode de la Ville de Paris': 'Palais Galliera',
    "Musée Cernuschi – Musée des Arts de l'Asie de la Ville de Paris": 'Musée Cernuschi',
    'Maison de Victor Hugo – Hauteville House, Paris': 'Maison de Victor Hugo',
    'Ateneum Art Museum, Helsinki': 'Ateneum',
    'Tretyakov Gallery, Moscow': 'Tretyakov Gallery',
    'State Russian Museum, Saint Petersburg': 'State Russian Museum',
    'Wellcome Collection, London': 'Wellcome Collection',
    'Lenbachhaus, Munich': 'Lenbachhaus',
    'Wien Museum, Vienna': 'Wien Museum',
    'Museum of New Zealand Te Papa Tongarewa, Wellington': 'Te Papa',
    'Kunsthistorisches Museum, Vienna': 'Kunsthistorisches Museum',
    'National Galleries of Scotland, Edinburgh': 'National Galleries of Scotland',
    'Museo del Prado, Madrid': 'Museo del Prado',
    "Musée d'Orsay, Paris": "Musée d'Orsay",
    'Musée du Louvre, Paris': 'Louvre',
    'Tate, London': 'Tate',
    'Hungarian National Gallery, Budapest': 'Hungarian National Gallery',
    'Museum of Modern Art, New York': 'MoMA',
    'The Museum of Modern Art, New York': 'MoMA',
    'British Library, London': 'British Library',
    'Bibliothèque nationale de France, Paris': 'Bibliothèque nationale de France',
    'Art Gallery of New South Wales, Sydney': 'Art Gallery of New South Wales',
    'National Gallery of Victoria, Melbourne': 'National Gallery of Victoria',
    'Art Gallery of South Australia, Adelaide': 'Art Gallery of South Australia',
    'National Gallery of Canada, Ottawa': 'National Gallery of Canada',
    'National Gallery of Slovenia, Ljubljana': 'National Gallery of Slovenia',
    'Latvian National Museum of Art, Riga': 'Latvian National Museum of Art',
    'National Museum of Art of Romania, Bucharest': 'National Museum of Art of Romania',
    'Museo Nacional de Bellas Artes, Buenos Aires': 'Museo Nacional de Bellas Artes, Buenos Aires',
    'Musée de la Vie romantique, Paris': 'Musée de la Vie romantique',
    'Museu Nacional de Belas Artes, Rio de Janeiro': 'Museu Nacional de Belas Artes',
    'Museo Nacional de Arte, Mexico City': 'Museo Nacional de Arte',
}


def short(name):
    if not name:
        return name
    return SHORT.get(name.strip(), name)


# Circa (brand book, Paul's pick, 19 Dec 2026): written "ca." everywhere a date is shown.
CIRCA = re.compile(r'(?<![\w.])(?:c\.|C\.|Ca\.|circa|Circa|about|About)\s?(?=[\d\[(])')


def circa(s):
    return CIRCA.sub('ca. ', s) if s else s
