import tempfile, unittest, json
from pathlib import Path
from decimal import Decimal
from cost_estimator import seedance_cost
from video_job import run
class Examples(unittest.TestCase):
    def test_reference_minimum(self):
        self.assertEqual(seedance_cost(5), Decimal('0.980'))
        self.assertEqual(seedance_cost(5, reference_seconds='2.4'), Decimal('1.053'))
        self.assertEqual(seedance_cost(5, reference_seconds='6.5'), Decimal('1.3455'))
        with self.assertRaises(ValueError): seedance_cost(3)
        with self.assertRaises(ValueError): seedance_cost(5, reference_seconds=0)
    def test_resume_without_resubmission(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'job.json'; calls=[]; status=['pending','done']
            def fake(method,path,key,payload=None):
                calls.append(method)
                return {'request_id':'test-job'} if method=='POST' else {'status':status.pop(0)}
            ticks=iter([0,0,2])
            with self.assertRaises(TimeoutError):
                run({'model':'wan-3'},'secret',p,timeout=1,transport=fake,sleep=lambda _:None,clock=lambda:next(ticks))
            result=run({'model':'wan-3'},'secret',p,transport=fake)
            self.assertEqual(calls.count('POST'),1)
            self.assertEqual(result['status'],'done')
            self.assertNotIn('secret',p.read_text())
    def test_failed_and_ambiguous_submission(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'job.json';calls=[]
            def fail(method,path,key,payload=None):
                calls.append(method)
                if method=='POST':raise TimeoutError('unknown submission outcome')
            with self.assertRaises(TimeoutError):run({},'secret',p,transport=fail)
            self.assertEqual(calls,['POST']); self.assertFalse(p.exists())
            p.write_text(json.dumps({'request_id':'test','payload':{}}))
            with self.assertRaises(RuntimeError):run({},'secret',p,transport=lambda *a:{'status':'failed'})
if __name__ == '__main__':unittest.main()
