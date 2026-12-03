"""Prepare reviewed GitHub Release assets locally. Never connects to GitHub."""
import argparse,hashlib,json,re,shutil,struct
from pathlib import Path
from PIL import Image

def prepare(review_path,out,release=None):
    review_path=review_path.resolve(strict=True)
    review=json.loads(review_path.read_text())
    if review.get('schemaVersion')!=1 or not isinstance(review.get('images'),list):raise ValueError('Unsupported review format')
    selected=[i for i in review['images'] if i.get('approvedForPublic') is True]
    if len(selected)>999:raise ValueError('Partition the catalog before exceeding999 images')
    if out.exists():raise ValueError('Use a new output directory; existing exports are preserved')
    if release is not None and not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{0,95}',release):raise ValueError('Unsafe release tag')
    entries=[];files={};identities=set()
    for item in selected:
        if not item.get('rightsBasis','').strip():raise ValueError('Record the redistribution basis before publication')
        path=Path(item['localFile'])
        if not path.is_absolute():path=review_path.parent/path
        if path.is_symlink() or any(p.is_symlink() for p in path.parents):raise ValueError('Symlinks are not publication sources')
        path=path.resolve(strict=True)
        if not path.is_file() or not 0<path.stat().st_size<=12*1024*1024:raise ValueError('Unsupported file size')
        data=path.read_bytes()
        with Image.open(path) as im:
            if im.format not in ['PNG','JPEG']:raise ValueError('Expected PNG or JPEG')
            extension='.png' if im.format=='PNG' else '.jpg'
            width,height=im.size
            im.verify()
        if not(100<=width<=1600 and 50<=height<=1600):raise ValueError('Normalize the preview before publication')
        identity=item['audioUnit']
        if set(identity)!={'type','subtype','manufacturer'} or any(type(v)!=int or not 0<v<2**32 for v in identity.values()):raise ValueError('Exact AU identity required')
        key=tuple(identity[k] for k in ['type','subtype','manufacturer'])
        if key in identities:raise ValueError('Conflicting component identity')
        identities.add(key)
        title=item['productTitle'].strip()
        if not title or len(title)>160:raise ValueError('Product title required')
        major=item.get('majorVersion')
        if major is not None and (type(major)!=int or not 0<=major<1000):raise ValueError('Invalid version constraint')
        digest=hashlib.sha256(data).hexdigest();name=digest+extension;files[name]=path
        entries.append({'audioUnit':identity,'productTitle':title,'majorVersion':major,'asset':name,'sha256':digest,'bytes':len(data),'width':width,'height':height})
    out.mkdir(parents=True)
    for name,path in files.items():shutil.copyfile(path,out/name)
    manifest={'schemaVersion':1,'images':entries}
    if release is not None:manifest['releaseTag']=release
    (out/'catalog.json').write_text(json.dumps(manifest,indent=2)+'\n')
    return len(entries)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('review',type=Path);ap.add_argument('out',type=Path);ap.add_argument('--release');args=ap.parse_args()
    print(prepare(args.review,args.out,args.release),'approved image entries prepared locally; nothing uploaded')
