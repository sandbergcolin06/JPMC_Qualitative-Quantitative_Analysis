"""Execute all four notebooks in-place so GitHub displays code and saved outputs."""
from pathlib import Path
import nbformat
from nbclient import NotebookClient
ROOT=Path(__file__).resolve().parent
for path in sorted(ROOT.glob('0[1-4]_*.ipynb')):
    print('Executing',path.name,flush=True)
    nb=nbformat.read(path,as_version=4)
    NotebookClient(nb,timeout=600,kernel_name='python3',resources={'metadata':{'path':str(ROOT)}}).execute()
    nbformat.write(nb,path)
print('Completed all notebooks.')
