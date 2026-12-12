"""Offline workflow regressions. No network, external accounts, or paid generation."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1] / 'plugins/pro-motion'
SK = ROOT / 'skills'
CORE = SK / 'pro-motion/scripts'
AI = SK / 'pro-motion-aigc/scripts'
WEB = SK / 'pro-motion-web/scripts'


class Project(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.d = Path(d.name)

    def cmd(self, *args, rc=0, data=None):
        env = {**os.environ, 'PYTHONDONTWRITEBYTECODE': '1', 'GIT_AUTHOR_NAME': 'Tests',
               'GIT_AUTHOR_EMAIL': 'test@example.invalid', 'GIT_COMMITTER_NAME': 'Tests',
               'GIT_COMMITTER_EMAIL': 'test@example.invalid'}
        for key in ('CRAFT_GATE_BYPASS', 'GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE'):
            env.pop(key, None)
        result = subprocess.run(args, cwd=self.d, input=data, env=env,
                                capture_output=True, text=True, timeout=45)
        log = result.stdout + result.stderr
        self.assertNotIn('Traceback (most recent call last)', log)
        self.assertEqual(result.returncode, rc, log)
        return log

    def write(self, path, text='fixture'):
        dest = self.d / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding='utf8')
        return dest

    def hook(self, command='git commit -m test', rc=2):
        payload = dict(cwd=str(self.d), tool_name='Bash', tool_input={'command': command})
        return self.cmd(sys.executable, ROOT / 'hooks/craft_gate_hook.py',
                        data=json.dumps(payload), rc=rc)

    def test_tempo(self):
        sys.path.insert(0, str(CORE))
        from tempo import refine
        events = [i * .5 + (.013 if i % 3 else 0) for i in range(16)]
        beat, strength = refine(.512, events, [t+.25 for t in events])
        self.assertAlmostEqual(beat, .5, places=3)
        self.assertGreater(strength, .98)
        self.assertEqual(refine(.5, [0, 1]), (.5, 0.0))

    def test_install(self):
        self.cmd(sys.executable, CORE / 'doctor.py')
        self.cmd(sys.executable, CORE / 'doctor.py', '--skills', self.d, rc=1)

    def test_setup_preserves_work_and_ignores_cache(self):
        self.write('film.js', 'custom')
        self.write('tools/ship_check.py', 'custom check')
        self.cmd('bash', CORE / 'setup.sh', self.d, rc=2)
        self.cmd('bash', CORE / 'setup.sh', self.d, rc=2)
        self.assertEqual((self.d / 'film.js').read_text(), 'custom')
        self.assertEqual((self.d / 'tools/ship_check.py').read_text(), 'custom check')
        self.assertFalse(list((self.d / 'tools').glob('yt-dlp*')))
        self.assertTrue((self.d / 'tools/seek-check.cjs').is_file())

    def test_unrelated_project(self):
        self.hook(rc=0)

    def test_docs_first_then_code(self):
        self.cmd('git', 'init', '-q')
        self.write('docs/site/technique-sheets.md')
        self.cmd('git', 'add', 'docs')
        self.hook(rc=0)
        self.write('site/index.html')
        self.cmd('git', 'add', 'site')
        self.assertIn('Missing web review', self.hook())
        self.write('docs/critic-review.md', 'VERDICT: PASS')
        self.assertIn('Missing web review', self.hook())
        self.write('docs/site/critic-review.md', 'VERDICT: PASS\nVERDICT: FAIL')
        self.assertIn('latest', self.hook())
        self.write('docs/site/critic-review.md', 'VERDICT: PASS')
        self.assertIn('no layer dump', self.hook())

    def test_actual_film_marker(self):
        self.write('docs/shotmap.md')
        self.hook('node tools/render-fast.js film.html stills --stills 1', rc=0)
        self.assertIn('film_gate', self.hook('node tools/render-fast.js film.html out/film.mp4'))

    def test_ai_stage_flag(self):
        self.write('docs/ai-film/story.md')
        self.write('docs/critic-review.md', 'VERDICT: PASS')
        self.assertIn('ai_film_gate ship', self.hook())

    def test_duplicate_references(self):
        from PIL import Image
        self.write("refs/technique-sheets.md", "".join(
            f"### case{i}\npalette transition signature ref0_sheet.jpg\n" for i in range(6)))
        for i in range(6):
            Image.new("RGB",(32,32),(i*32,0,0)).save(self.d / f"refs/ref{i}_sheet.jpg")
        self.cmd(sys.executable,CORE/"refs_gate.py",".",rc=1)
        self.write("refs/technique-sheets.md", "".join(
            f"### case{i}\npalette transition signature ref{i}_sheet.jpg\n" for i in range(6)))
        self.cmd(sys.executable,CORE/"refs_gate.py",".")

    def test_tools_unique(self):
        self.write('docs/tools.md', '|need|choices|pick|why|cost|\n|draw|A/A/a|A|fast|free|')
        self.cmd(sys.executable, CORE / 'tools_check.py', '.', rc=1)

    def test_kiln(self):
        path = AI.parent / 'assets/kiln.json'
        self.cmd(sys.executable, CORE / 'continuity.py', path)
        self.cmd(sys.executable, AI / 'shot_compiler.py', path, '--out', 'prompts.md')
        prompts = (self.d / 'prompts.md').read_text()
        self.assertNotRegex(prompts, r'(?i)\b(cheek|face|skin|ears|eye|characters)\b')
        for key in ('unknown', 'invalid'):
            arg = path
            if key == 'invalid':
                doc = json.loads(path.read_text())
                doc['shots'][0]['camera']['stop'] = 0
                arg = self.write('invalid.json', json.dumps(doc))
            self.cmd(sys.executable, AI / 'shot_compiler.py', arg, '--out', 'prompts.md',
                     '--id', 'lip' if key == 'invalid' else key, rc=1)
            self.assertEqual(prompts, (self.d / 'prompts.md').read_text())

    def test_proof(self):
        self.write('ref.md', '| https://www.awwwards.com/sites/alpha | 220 ms |\n| https://www.awwwards.com/sites/beta | 300 ms |')
        self.write('html/alpha', '<title>Awwwards SOTD</title><h2>Site of the Day - Jun 3, 2025</h2>')
        self.write('html/beta', '<title>Awwwards Nominee</title><h2>Site of the Day - Jun 3, 2025</h2>')
        self.cmd(sys.executable, WEB / 'award_proof.py', 'ref.md', '--minimum', '2',
                 '--save', '--archive', 'html', rc=1)
        record = json.loads((self.d / 'ref.proof.json').read_text())
        self.assertFalse(record['listings']['beta']['qualified'])
        self.assertTrue(record['listings']['alpha']['qualified'])

    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'requires FFmpeg')
    def test_web_order_and_ship(self):
        self.cmd('git', 'init', '-q')
        self.write('docs/site/refs/ref.json', '{"url":"https://example.org","m":{"layers":[{"tag":"h1"}]}}')
        self.write('docs/site/technique-sheets.md',''.join(f'### Frame {i}\nhero layer sandwich what code adds signature borrow\n' for i in range(3)))
        self.write('docs/site/style-frames.md','Register: restraint\nPicked: a\n### a-vs-ref.jpg\nCore gap: spacing')
        from PIL import Image
        Image.new('RGB',(64,32)).save(self.d/'docs/site/a-vs-ref.jpg')
        self.cmd('git','add','docs')
        self.cmd('git','commit','-qm','research')
        self.cmd(sys.executable, WEB/'web_gate.py','.')
        self.write('site/app.tsx','matchMedia("(prefers-reduced-motion: reduce)")')
        self.cmd('ffmpeg','-v','error','-f','lavfi','-i','testsrc2=s=90x160:r=12:d=1','-an','docs/site/phone.mp4')
        table=''.join(f'| https://www.awwwards.com/sites/ref-{i} | 250 ms |\n' for i in range(6))
        doc=self.write('docs/site/award-mechanisms.md',table)
        for i in range(6):
            self.write(f'archive/ref-{i}', '<title>Awwwards SOTD</title><h2>Site of the Day - Jan 3, 2025</h2>')
        self.cmd(sys.executable,WEB/'award_proof.py',doc,'--archive','archive','--save','--minimum','6')
        self.cmd('git','add','site')
        self.cmd('git','commit','-qm','site')
        self.cmd(sys.executable, WEB/'web_gate.py','.','--ship')
        doc.write_text(table.replace('250','450'))
        self.assertIn('Refresh', self.cmd(sys.executable, WEB/'web_gate.py','.','--ship',rc=1))

    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'requires FFmpeg')
    def test_board_to_ship(self):
        from PIL import Image
        self.write('docs/tools.md','|need|choices|pick|why|cost|\n|draw|A/B/C|A|fast|free|')
        root='docs/ai-film/'
        self.write(root+'story.md','therefore but therefore but')
        self.write(root+'shotlist.md','|shot|time|music|size|angle|lens|move|action|screen|expression|hero|others|world|link|\n|01|0-2|pulse|CU|low|35|pan|rise|L|joy|jump|wave|rain|open|')
        for name in ('prompts','bible','retro'):
            self.write(root+name+'.md','high angle, overcast')
        self.write(root+'budget.md','480p')
        self.write(root+'APPROVED-board.md','2026-01-01\nUser quote: synthetic test fixture')
        self.write(root+'boards/one.png')
        Image.new('RGB',(32,32)).save(self.d/root/'boards/one.png')
        (self.d/'out').mkdir()
        self.cmd('ffmpeg','-v','error','-f','lavfi','-i','testsrc2=s=128x96:r=12:d=1','-an','out/animatic.mp4')
        gate = [sys.executable,AI/'ai_film_gate.py','.', '--stage']
        self.cmd(*gate,'video')
        self.assertIn('final MP4',self.cmd(*gate,'ship',rc=1))
        shutil.copy(self.d/'out/animatic.mp4',self.d/'out/final.mp4')
        self.cmd(*gate,'ship',rc=1)
        self.write('out/final.mp4','')
        self.cmd(*gate,'ship',rc=1)
        self.cmd('ffmpeg','-v','error','-y','-f','lavfi','-i','testsrc2=s=160x120:r=24:d=1','-an','out/final.mp4')
        self.cmd(*gate,'ship')
        self.cmd(sys.executable,CORE/'ship_check.py','out/final.mp4','--no-premium',rc=1)


if __name__ == '__main__':
    unittest.main()
