import os

dname_cwd=os.getcwd()
dname='emails'
fname_email=os.listdir(dname)
print(fname_email)
for fname in fname_email:
    fname_joined=os.path.join(dname_cwd,dname,fname)
    print(fname_joined)