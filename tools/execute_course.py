"""Test course notebooks in separate kernels. Only run after reviewing the code."""
import argparse
import concurrent.futures as cf
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
os.environ.update(
    PYTHONUTF8='1', PYTHONDONTWRITEBYTECODE='1', MPLBACKEND='module://matplotlib_inline.backend_inline',
    JUPYTER_PLATFORM_DIRS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', OMP_NUM_THREADS='1',
    NUMEXPR_NUM_THREADS='1', LOKY_MAX_CPU_COUNT='2', PATH=str(Path(sys.executable).parent)+os.pathsep+os.environ['PATH'],
)


def verify(path, write_outputs, required):
    import nbformat
    from nbclient import NotebookClient
    nb = nbformat.read(path, as_version=4)
    nbformat.validate(nb)
    meta = nb.metadata.lesson
    lid = meta.id
    for cell in nb.cells:
        if cell.cell_type == 'code':
            cell.execution_count = None
            cell.outputs = []
    count = len(nb.cells)
    key_text = '\n'.join(c.source for c in nb.cells if c.cell_type == 'markdown')
    ordinary = re.findall(r'\*\*پرسش ([۱-۹]): گزینه‌ی ([۱-۴])\.', key_text)
    advanced = re.findall(r'\*\*سناریوی ([۱-۹]): گزینه‌ی ([۱-۴])\.', key_text)
    statements = ['import quiz as _quiz_module']
    for exam, items, table in [(lid, ordinary, 'ANSWER_KEYS'),(meta.get('chapter_exam'), advanced, 'EXAM_KEYS')]:
        if exam is None:
            assert not items
            continue
        assert len(items) >= 4, (lid, table)
        statements.append(f'assert len(_quiz_module.{table}[{exam!r}]) == {len(items)}')
        for position,(q, a) in enumerate(items,1):
            assert int(q)==position
            statements.append(f'assert _quiz_module._digest({exam!r}, {position}, {int(a)!r}) == _quiz_module.{table}[{exam!r}][{position-1}]')
    if meta.track == 'python' and lid=='11.3' and required:
        statements.append('assert has_torch and len(reference) == 48')
    if meta.track == 'git-github':
        statements.extend(['import playground as _room', 'assert _room.playground().is_dir()'])
    nb.cells.append(nbformat.v4.new_code_cell('\n'.join(statements)))
    located = False
    samples = []
    for pos,cell in enumerate(nb.cells[:count]):
        if 'graded-practice' in cell.metadata.get('tags',[]):
            test = re.search(r'```python\n(.*?)\n```',nb.cells[pos+1].source,re.S)
            assert test is not None
            solution = test.group(1)
            nb.cells.append(nbformat.v4.new_code_cell(solution + f'\n\nassert run_exercise({lid!r}, solve) is True\nimport contextlib, io\nwith contextlib.redirect_stdout(io.StringIO()):\n    assert run_exercise({lid!r}, lambda *args: object()) is False'))
            located = True
        if cell.cell_type=='markdown' and 'پاسخ پیشنهادی تمرین' in cell.source:
            for tag,ans in re.findall(r'پاسخ پیشنهادی تمرین\s*([۱-۳])</summary>(.*?)</details>',cell.source,re.S):
                if lid=='6.3' and meta.track=='git-github' and tag=='۲':
                    continue
                for snippet in re.findall(r'```python\n(.*?)\n```',ans,re.S):
                    samples.append(snippet)
    assert located,lid
    if meta.track=='python':
        assert len(samples)==3, lid
    for snippet in samples:
        nb.cells.append(nbformat.v4.new_code_cell(snippet))
    if meta.track=='git-github' and lid=='5.2':
        nb.cells.append(nbformat.v4.new_code_cell('assert bump("v1.1.0", "minor") == "v1.2.0"'))
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as temp:
        stage=Path(temp)/'lessons'
        cwd=stage/path.parent.name
        cwd.mkdir(parents=True)
        for helper in path.parents[1].glob('*.py'):
            shutil.copyfile(helper,stage/helper.name)
        if (path.parent/'data').exists():
            shutil.copytree(path.parent/'data',cwd/'data')
        client=NotebookClient(nb,kernel_name='python3',timeout=150,allow_errors=False,record_timing=False)
        nb=client.execute(cwd=str(cwd))
        for c in nb.cells:
            if c.cell_type!='code':
                continue
            assert c.execution_count is not None
            c.metadata.pop('execution',None)
            for output in c.outputs:
                text=output.get('text','')
                if re.search(r'fatal:|ModuleNotFoundError|FileNotFoundError|[A-Za-z]:[\\/]Users[\\/]|AppData|/tmp/|/home/runner/',text,re.I):
                    raise ValueError((c.id,text[:450]))
                if output.output_type=='error':
                    raise ValueError((c.id,output.ename))
                if output.get('name')=='stderr' and text.strip():
                    print('Warning',c.id,text[:170])
    nb.cells=nb.cells[:count]
    # Test not just execution, but the results the worked answers rely on.
    worked = [c for c in nb.cells if 'worked-example' in c.metadata.get('tags', [])]
    assert len(worked) == 2, (lid, 'expected two worked examples')
    challenges = [c for c in nb.cells if 'challenge-example' in c.metadata.get('tags', [])]
    workshops = [c for c in nb.cells if 'field-work' in c.metadata.get('tags', [])]
    assert len(workshops) == int(bool(meta.get('chapter_exam'))) == int(bool(meta.get('workshop'))), lid
    assert len(challenges) == int('project_lab' in meta) + int('deep_lab' in meta), lid
    if workshops:
        task = meta['workshop']
        answer = str(task['answer'])
        assert answer.isascii() and answer.isdecimal(), (lid, 'workshop answer')
        localized = answer.translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))
        assert task['title'] in workshops[0].source and f'پاسخ مرحلهٔ اول: {localized}**' in workshops[0].source, lid
    for demo in worked + challenges:
        output = ''.join(o.get('text', '') for o in demo.outputs if o.get('name') == 'stdout')
        assert output.rstrip('\n') == demo.metadata['expected_stdout'], (lid, demo.id, output)
    nbformat.validate(nb)
    if write_outputs:
        path.write_text(nbformat.writes(nb,version=4).rstrip()+'\n',encoding='utf-8',newline='\n')
    print(meta.track,lid,'OK',sum(c.cell_type=='code' for c in nb.cells),'cells',len(samples),'example solutions')


def one(path,args):
    flags=['--single',str(path)]
    if args.write:
        flags.append('--write')
    if args.require_torch:
        flags.append('--require-torch')
    res=subprocess.run([sys.executable,'-X','utf8',str(Path(__file__).resolve()),*flags],capture_output=True,
                       encoding='utf-8',errors='replace',timeout=350)
    return res.returncode, path.name+' '+res.stdout[-420:]+res.stderr[-1050:]


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true',help='Store clean example outputs after verifying all tests for this notebook')
    parser.add_argument('--require-torch',action='store_true')
    parser.add_argument('--jobs',type=int,default=2)
    parser.add_argument('--single',type=Path)
    parser.add_argument('--only',nargs='*')
    args=parser.parse_args()
    if args.single:
        verify(args.single,args.write,args.require_torch)
        return 0
    paths=sorted(ROOT.glob('lessons/*/*.ipynb'))
    if args.only:
        paths=[p for p in paths if json.loads(p.read_text(encoding='utf-8'))['metadata']['lesson']['id'] in args.only]
    assert paths
    failed=0
    with cf.ThreadPoolExecutor(max_workers=args.jobs) as queue:
        for status,details in queue.map(lambda p:one(p,args),paths):
            failed+=int(bool(status))
            print(details.strip(),flush=True)
    print('passed',len(paths)-failed,'of',len(paths))
    return int(failed!=0)


if __name__=='__main__':
    raise SystemExit(main())
