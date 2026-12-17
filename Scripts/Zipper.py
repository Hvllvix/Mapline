import pathlib
import zipfile

ProcessedDir = pathlib.Path(__file__).resolve().parent.parent / 'Data' / 'Processed'
Archive = ProcessedDir / 'Processed.zip'
Files = sorted(Path for Path in ProcessedDir.iterdir() if Path.is_file() and Path != Archive)

if Files and not Archive.exists() :
    with zipfile.ZipFile(Archive, 'w', zipfile.ZIP_DEFLATED) as Zipped :
        for Path in Files : Zipped.write(Path, Path.name)
    print(f'Zipped {len(Files)} files into {Archive.name} ({Archive.stat().st_size / 1e6:.1f} MB)')

elif Archive.exists() and not Files :
    with zipfile.ZipFile(Archive) as Zipped : Zipped.extractall(ProcessedDir)
    print(f'Unzipped {Archive.name} into {ProcessedDir}')

else :
    print('Nothing to do: data and archive are both present' if Files else 'No processed data or archive found')