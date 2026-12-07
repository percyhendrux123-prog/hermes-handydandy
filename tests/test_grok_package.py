"""Test the opt-in manual handoff package with no Hermes host."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class GrokPackage(unittest.TestCase):
    def test_only_explicit_human_invocation(self):
        manifest = json.loads((ROOT / '.grok-plugin/plugin.json').read_text())
        self.assertEqual(manifest['name'], 'axiom-handydandy')
        self.assertFalse(set(manifest) & {'hooks', 'mcpServers', 'agents', 'commands', 'lspServers'})
        skill = ROOT / manifest['skills'] / 'handoff' / 'SKILL.md'
        self.assertIn('\ndisable-model-invocation: true\n---', skill.read_text())

    def test_template_keeps_the_five_handoff_sections(self):
        manifest = json.loads((ROOT / '.grok-plugin/plugin.json').read_text())
        skill = ROOT / manifest['skills'] / 'handoff' / 'SKILL.md'
        self.assertIn('(template.md)', skill.read_text())
        self.assertEqual([line for line in skill.with_name('template.md').read_text().splitlines()
                          if line.startswith('## ')], [
            '## Standing orders and approvals still in force',
            '## State of each workstream',
            '## Open items and owners',
            '## Next action',
            '## What was not touched',
        ])
