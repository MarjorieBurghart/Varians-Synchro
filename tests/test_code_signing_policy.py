"""Politique de signature (« Code signing policy »), condition de la
signature gratuite de SignPath Foundation (https://signpath.org/terms) :
la page dit la phrase demandée par SignPath, les rôles de l'équipe et la
politique de confidentialité, et le README y renvoie sous ce titre.

Marjorie Burghart est la seule personne de l'équipe : elle tient les trois
rôles. Le compte GitHub PhiJaiC est piloté par un assistant IA : il propose
des PR, qu'elle relit et fusionne ; il n'a aucun rôle."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POLICY = ROOT / 'docs' / 'CODE_SIGNING_POLICY.md'


def test_the_policy_has_the_sentence_required_by_signpath():
    text = POLICY.read_text(encoding='utf-8')
    assert text.startswith('# Code signing policy\n')
    assert 'Free code signing provided by SignPath.io, certificate by SignPath Foundation' in text


def test_the_policy_names_the_roles_and_the_ai_account():
    text = POLICY.read_text(encoding='utf-8')
    roles = text[text.index('## Team roles'):]
    roles = roles[:roles.index('\n## ', 1)]
    assert 'Committers and reviewers: Marjorie Burghart (@MarjorieBurghart)' in roles
    assert 'Approvers: Marjorie Burghart (@MarjorieBurghart)' in roles
    assert 'PhiJaiC' not in roles
    changes = text[text.index('## How changes are made'):]
    assert '@PhiJaiC' in changes and 'AI' in changes and 'pull request' in changes


def test_the_policy_states_the_privacy_policy():
    text = POLICY.read_text(encoding='utf-8')
    privacy = text[text.index('## Privacy policy'):]
    assert ('This program will not transfer any information to other networked systems unless specifically '
            'requested by the user or the person installing or operating it') in ' '.join(privacy.split())
    assert 'IIIF' in privacy


def test_the_readme_links_the_policy_under_its_name():
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    assert '## Code signing policy' in readme
    assert '(docs/CODE_SIGNING_POLICY.md)' in readme
    assert '(docs/CODE_SIGNING_POLICY.md)' in (ROOT / 'DOCS_INDEX.md').read_text(encoding='utf-8')
