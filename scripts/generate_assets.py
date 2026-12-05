"""Build the selected theme. Existing orbital generator remains available."""
import argparse
from north_pole import ROOT, generate

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--theme',choices=['christmas','orbital'],default='christmas')
    args=p.parse_args()
    if args.theme=='christmas':generate()
    else:
        import build_profile
        build_profile.hero();build_profile.winter_transmission();build_profile.console()
        build_profile.projects();build_profile.toolkit();build_profile.trajectory();build_profile.footer()
    if 'assets/winter-ops/dossier.svg' in (ROOT/'README.md').read_text(encoding='utf-8'):
        from winter_ops import generate as tactical_generate
        tactical_generate()
    if 'assets/frozen-bunker/' in (ROOT/'README.md').read_text(encoding='utf-8'):
        if 'TASK FORCE 141' in (ROOT/'README.md').read_text(encoding='utf-8'):
            from tf141_campaign import generate as bunker_generate
        else:
            from frozen_bunker import generate as bunker_generate
        bunker_generate()
    print('Built',args.theme,'artwork. README content is managed separately.')
