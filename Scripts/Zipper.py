"""Zip or unzip the project data and models.

Usage (from anywhere) :
    python Scripts/Zipper.py                 each job : zip if its archive is missing, unzip if it exists
    python Scripts/Zipper.py Data            only the Data job (Data, Models)
    python Scripts/Zipper.py --rezip         rebuild archives even if they exist
    python Scripts/Zipper.py --force         unzip over files that differ from the archive
"""
import sys, zlib, shutil, zipfile
from collections import Counter
from pathlib import Path

Root = Path(__file__).resolve().parent.parent
Jobs = {
    'Data' : {'Sources' : [Root / 'Data' / 'Maps', Root / 'Data' / 'Processed'], 'Zip' : Root / 'Data' / 'Zipped' / 'Data.zip'},
    'Models' : {'Sources' : [Root / 'Models'], 'Zip' : Root / 'Models' / 'Zipped' / 'Models.zip'},
}
Force, Rebuild = '--force' in sys.argv, '--rezip' in sys.argv
Only = [Name for Name in sys.argv[1:] if not Name.startswith('--')] or list(Jobs)


class Failure(Exception) : pass


Relative = lambda Item : Item.relative_to(Root).as_posix()
Megabytes = lambda Item : f'{Item.stat().st_size / 1e6:,.1f} MB'


def Checksum(File) :
    Value = 0
    with open(File, 'rb') as Handle :
        for Chunk in iter(lambda : Handle.read(1 << 20), b'') : Value = zlib.crc32(Chunk, Value)
    return Value


def Collect(Job) :
    Missing = [Relative(Source) for Source in Job['Sources'] if not Source.is_dir()]
    if Missing : raise Failure(f'missing folders : {Missing}')
    Skip = Job['Zip'].parent
    Found = [Item for Source in Job['Sources'] for Item in sorted(Source.rglob('*')) if Item.is_file() and Skip not in Item.parents]
    if not Found : raise Failure('no files to zip')
    Duplicates = [Key for Key, Count in Counter(Relative(Item).lower() for Item in Found).items() if Count > 1]
    if Duplicates : raise Failure(f'paths that differ only by case : {Duplicates}')
    return Found


def Zip(Name, Job) :
    Found = Collect(Job)
    Empty = [Relative(Item) for Item in Found if Item.stat().st_size == 0 and Item.name != '.gitkeep']
    if Empty : print(f'[{Name}] warning, empty files : {Empty}')
    Job['Zip'].parent.mkdir(parents = True, exist_ok = True)
    Temp = Job['Zip'].with_name(Job['Zip'].name + '.part')
    try :
        with zipfile.ZipFile(Temp, 'w', zipfile.ZIP_DEFLATED, compresslevel = 6) as Archive :
            for Item in Found : Archive.write(Item, Relative(Item))
        with zipfile.ZipFile(Temp) as Archive :
            Bad = Archive.testzip()
            if Bad : raise Failure(f'corrupt entry after writing : {Bad}')
            if len(Archive.namelist()) != len(Found) : raise Failure('archive and folder disagree on the file count')
        Temp.replace(Job['Zip'])
    finally :
        Temp.unlink(missing_ok = True)
    print(f'[{Name}] zipped {len(Found)} files -> {Relative(Job["Zip"])} ({Megabytes(Job["Zip"])})')


def Unzip(Name, Job) :
    with zipfile.ZipFile(Job['Zip']) as Archive :
        Bad = Archive.testzip()
        if Bad : raise Failure(f'corrupt entry : {Bad}')
        Entries = [Entry for Entry in Archive.infolist() if not Entry.is_dir()]
        if not Entries : raise Failure('archive is empty')
        Names = [Entry.filename for Entry in Entries]
        Duplicates = [Key for Key, Count in Counter(Key.lower() for Key in Names).items() if Count > 1]
        if Duplicates : raise Failure(f'duplicate entries in the archive : {Duplicates}')
        Allowed = tuple(f'{Relative(Source)}/' for Source in Job['Sources'])
        Outside = [Key for Key in Names if '\\' in Key or not Key.startswith(Allowed) or not (Root / Key).resolve().is_relative_to(Root)]
        if Outside : raise Failure(f'entries outside the expected folders : {Outside[:5]}')
        Existing = [Entry for Entry in Entries if (Root / Entry.filename).exists()]
        Dirs = [Entry.filename for Entry in Existing if (Root / Entry.filename).is_dir()]
        if Dirs : raise Failure(f'a folder is in the way of a file : {Dirs[:5]}')
        Same = [Entry for Entry in Existing if (Root / Entry.filename).stat().st_size == Entry.file_size and Checksum(Root / Entry.filename) == Entry.CRC]
        Differ = [Entry.filename for Entry in Existing if Entry not in Same]
        if Differ and not Force : raise Failure(f'{len(Differ)} files already exist with different content, rerun with --force to overwrite : {Differ[:5]}')
        Todo = [Entry for Entry in Entries if Entry not in Same]
        for Entry in Todo :
            Target = Root / Entry.filename
            Target.parent.mkdir(parents = True, exist_ok = True)
            Temp = Target.with_name(Target.name + '.part')
            try :
                with Archive.open(Entry) as Source, open(Temp, 'wb') as Out : shutil.copyfileobj(Source, Out)
                Temp.replace(Target)
            finally :
                Temp.unlink(missing_ok = True)
    print(f'[{Name}] unzipped {len(Todo)} files ({len(Differ)} overwritten), {len(Same)} already identical -> {Relative(Job["Zip"])}')


Unknown = [Name for Name in Only if Name not in Jobs]
if Unknown : sys.exit(f'unknown job {Unknown}, choose from {list(Jobs)}')

Failed = []
for Name in Only :
    Job = Jobs[Name]
    try :
        if Job['Zip'].exists() and not Rebuild : Unzip(Name, Job)
        else : Zip(Name, Job)
    except (Failure, zipfile.BadZipFile, OSError) as Error :
        Failed.append(Name)
        print(f'[{Name}] FAILED : {Error}')
sys.exit(1 if Failed else 0)
