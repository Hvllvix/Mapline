import pathlib, zipfile

ProcessedDir = pathlib.Path(__file__).resolve().parent.parent / 'Data' / 'Processed'
Archive = ProcessedDir / 'Processed.zip'
files = sorted(path for path in ProcessedDir.iterdir() if path.is_file() and path != Archive)

if files and not Archive.exists() :
    with zipfile.ZipFile(Archive, 'w', zipfile.ZIP_DEFLATED) as zipped :
        for path in files : zipped.write(path, path.name)
    print(f'Zipped {len(files)} files into {Archive.name} ({Archive.stat().st_size / 1e6:.1f} MB)')

elif Archive.exists() and not files :
    with zipfile.ZipFile(Archive) as zipped : zipped.extractall(ProcessedDir)
    print(f'Unzipped {Archive.name} into {ProcessedDir}')

else :
    print('Nothing to do: data and archive are both present' if files else 'No processed data or archive found')