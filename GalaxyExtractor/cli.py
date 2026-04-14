import argparse
from .pipeline import run_pipeline

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--input',nargs='+',required=True)
    p.add_argument('--output',required=True)
    a=p.parse_args()
    run_pipeline(a.input,a.output)

if __name__=='__main__':
    main()
