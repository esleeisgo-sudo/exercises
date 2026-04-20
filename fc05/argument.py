import sys

if __name__=='__main__':
    print('hello AIE world!')
    print('len',len(sys.argv))
    for i,var in enumerate(sys.argv):
        print(i,var)

from argparse import ArgumentParser

if __name__ == '__main__':
    print('hello AIE world!')
    parser=ArgumentParser()
    parser.add_argument('--greeting',type=str,default='hi')
    parser.add_argument('--name',type=str,default='unknown',help='your name')
    args=parser.parse_args()
    print(args)
    print(args.greeting)
    print(args.name)