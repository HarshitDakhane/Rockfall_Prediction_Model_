import nbformat, glob, os

# Recursively find all notebooks under repo
files = glob.glob('**/*.ipynb', recursive=True)

for f in files:
    try:
        nb = nbformat.read(f, as_version=4)
    except Exception as e:
        print(f'Failed to read {f}: {e}')
        continue

    changed = False
    for cell in nb.get('cells', []):
        # clear outputs
        if cell.get('outputs'):
            cell['outputs'] = []
            changed = True
        # clear execution count
        if cell.get('execution_count') is not None:
            cell['execution_count'] = None
            changed = True

    if changed:
        nbformat.write(nb, f)
        print('Stripped outputs:', f)
