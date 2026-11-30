import importlib.util, pathlib, tempfile, unittest, copy, json, subprocess, sys
P=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('arl',P/'scripts/arl.py'); a=importlib.util.module_from_spec(spec);spec.loader.exec_module(a)
class Tests(unittest.TestCase):
    def pair(self):
        r=json.loads((P/'templates/run.json').read_text()); r.update(run_id='r0',task='AHC027',framework_sha256='old',status='complete',allocated=100,verified_receipts=100,baseline_score=100,best_verified_score=130,evidence_path='raw/r0')
        r['protocol']={k:('x' if v=='replace-me' else v) for k,v in r['protocol'].items()}; b=copy.deepcopy(r); b.update(run_id='r1',arm='new',framework_sha256='new',best_verified_score=140,historical_best=135,historical_comparable=True);return r,b
    def test_pair(self):
        r,b=self.pair(); out=a.compare_pair(r,b); self.assertAlmostEqual(out['normalized_paired_effect'],.1);self.assertTrue(out['historical_breakthrough'])
    def test_mismatch(self):
        r,b=self.pair();b['protocol']['input_set_sha256']='y'
        with self.assertRaises(ValueError): a.compare_pair(r,b)
    def test_incomplete(self):
        r,b=self.pair();b['verified_receipts']=99
        with self.assertRaises(ValueError): a.compare_pair(r,b)
    def test_unknown_history(self):
        r,b=self.pair();b['historical_comparable']=False;self.assertIsNone(a.compare_pair(r,b)['historical_breakthrough'])
    def test_cli(self):
        with tempfile.TemporaryDirectory() as td:
            root=pathlib.Path(td)/'work'; cmd=[sys.executable,str(P/'scripts/arl.py')]
            subprocess.run(cmd+['init',str(root),'--config',str(P/'templates/project.json')],check=True,capture_output=True)
            subprocess.run(cmd+['record',str(root),'phase','--value','P1','--note','fixture'],check=True,capture_output=True)
            subprocess.run(cmd+['record',str(root),'spend','--allocations','2','--note','fixture'],check=True,capture_output=True)
            s=a.read(root/'state.json'); self.assertEqual(s['phase'],'P1');self.assertEqual(s['allocations'],2);self.assertEqual(s['unknown_cost_events'],1)
            out=pathlib.Path(td)/'hash.json';subprocess.run(cmd+['manifest',str(root),str(out)],check=True,capture_output=True);self.assertTrue(a.read(out)['files'])
if __name__=='__main__':unittest.main()
