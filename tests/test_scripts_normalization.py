"""Texte reconnu de toutes les écritures dans la comparaison (V0.8.6.3).

``automatic.normalize`` prépare le texte des lignes pour l'alignement
automatique et la ressemblance des groupes (``interpolation``). Il ne gardait
que les lettres a à z et les chiffres : l'arabe, l'hébreu, le grec, le
cyrillique, le chinois et le japonais devenaient des chaînes vides, et
l'alignement automatique ne voyait rien. Il garde maintenant les lettres et
les chiffres de toutes les écritures, sans les signes diacritiques (voyelles
arabes et hébraïques, accents, dakuten) ni le tatwil arabe ; æ et œ valent
ae et oe ; u/v et i/j restent confondus."""
from test_alignment import fixture_project
from varians_synchro.alignment import create_session
from varians_synchro.automatic import normalize, propose_alignment


def test_every_script_keeps_its_letters():
    for text in ('قال الشيخ الرئيس', 'בראשית ברא', 'Ἐν ἀρχῇ ἦν ὁ λόγος', 'Въ началѣ бѣ слово',
                 '春眠不覺曉', 'いろはにほへと', 'カタカナ', '한국어'):
        assert normalize(text), text


def test_spaces_and_punctuation_of_every_script_are_dropped():
    assert normalize('قال، الشيخ؛') == normalize('قال الشيخ')
    assert normalize('春眠、不覺曉。') == normalize('春眠不覺曉')
    assert normalize('« Въ началѣ — бѣ слово »') == normalize('Въначалѣбѣслово')


def test_vowel_signs_and_accents_are_ignored():
    assert normalize('قَالَ الشَّيْخُ') == normalize('قال الشيخ')
    assert normalize('בְּרֵאשִׁית בָּרָא') == normalize('בראשית ברא')
    assert normalize('Ἐν ἀρχῇ ἦν ὁ λόγος') == normalize('εν αρχη ην ο λογος')


def test_the_arabic_tatweel_is_ignored():
    assert normalize('الشـــيخ') == normalize('الشيخ')


def test_case_and_compatibility_forms_are_folded():
    assert normalize('ΛΟΓΟΣ') == normalize('λογος')            # sigma final compris
    assert normalize('ＡＢＣ１２') == normalize('abc12')        # pleine chasse
    assert normalize('ｶﾀｶﾅ') == normalize('カタカナ')            # demi-chasse


def test_latin_ligatures_match_their_letters():
    assert normalize('Cæsar et Phœbus') == normalize('Caesar et Phoebus')
    assert normalize('ÆTERNA') == normalize('aeterna')


def test_latin_comparison_is_unchanged():
    assert normalize('Iohánnes, CONVENIT!') == normalize('Johannes conuenit') == 'iohannesconuenit'
    assert normalize('ſanctus') == 'sanctus'


def _project_with(base_texts, htr_texts):
    project, witness = fixture_project()
    for line, text in zip(project['text_resources'][0]['lines'], base_texts):
        line['text'] = text
    for line, text in zip(witness['alto_sources'][0]['pages'][0]['lines'], htr_texts):
        line['text'] = text
    return project


def test_arabic_lines_are_aligned_automatically():
    project = _project_with(['قال الشيخ الرئيس', 'في كتاب الشفاء', 'والله أعلم'],
                            ['قَالَ الشَّيْخُ الرَّئِيسُ', 'فِي كِتَابِ الشِّفَاءِ', 'وَاللهُ أَعْلَمُ'])
    session = create_session(project, 'tei1', 'B')
    proposals = propose_alignment(project, session, min_match=3, min_support=.3)['proposals']
    assert len(proposals) == 3
    assert [p['base_keys'] for p in proposals] == [['A-p1::1'], ['A-p1::2'], ['A-p1::3']]


def test_japanese_lines_are_aligned_automatically():
    project = _project_with(['春眠不覺曉處處聞啼鳥', '夜來風雨聲花落知多少', 'いろはにほへとちりぬるを'],
                            ['春眠不覚暁処処聞啼鳥', '夜来風雨声花落知多少', 'いろはにほへとちりぬるを'])
    session = create_session(project, 'tei1', 'B')
    proposals = propose_alignment(project, session, min_match=3, min_support=.3)['proposals']
    assert [p['base_keys'] for p in proposals] == [['A-p1::1'], ['A-p1::2'], ['A-p1::3']]
