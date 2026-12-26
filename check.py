"""Reproducible validation in temporary directory; never changes the working tree."""
import argparse, pathlib, shutil, subprocess, sys, tempfile
ROOT=pathlib.Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--browser',action='store_true');p.add_argument('--build-only',action='store_true');args=p.parse_args()
with tempfile.TemporaryDirectory() as td:
 t=pathlib.Path(td)
 for d in ['src','scripts','tests']:shutil.copytree(ROOT/d,t/d)
 for f in ROOT.iterdir():
  if f.is_file() and not f.name.startswith('.'):shutil.copy2(f,t/f.name)
 original=(t/'index.html').read_bytes()
 subprocess.run([sys.executable,str(t/'scripts/build.py')],check=True,cwd=t)
 if (t/'index.html').read_bytes()!=original:raise SystemExit('Generated index differs. Run python scripts/build.py and commit the output.')
 print('PASS reproducible source build',flush=True)
 subprocess.run(['node','validate-release.cjs'],cwd=t,check=True)
 if not args.build_only:
  # Existing test modules expect their input files in a single working directory.
  for d in ['src','tests']:
   for f in (t/d).iterdir():
    if f.is_file() and not (t/f.name).exists():shutil.copy2(f,t/f.name)
  for f in sorted((t/'tests').glob('*.cjs')):subprocess.run(['node',f.name],cwd=t,check=True)
  if args.browser:
   for f in sorted((t/'tests').glob('test-*.py')):subprocess.run([sys.executable,f.name],cwd=t,check=True)
 print('Validation complete',flush=True)
