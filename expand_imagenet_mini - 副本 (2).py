#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)
#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)


#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

#H100 机器上
import os
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/train"
root="/home/chengwei.yang/opensource_datasets/ILSVRC-mini/Data/CLS-LOC/train"
val=os.path.join(os.path.dirname(root), 'val')
os.system(f"cp -r {root} {val}")
#root="/home/chengwei.yang/Data/datasets/ILSVRC-mini/Data/CLS-LOC/val"
expand_num=100

import shutil
files = os.listdir(root)
for file in files:
    subdir= os.path.join(root, file)
    for img in os.listdir(subdir):
        full_path =os.path.join(subdir, img)
        name, ext = os.path.splitext(img)
        print(name, ext)
        for i in range(expand_num):
            new_name = f"{name}_{i}{ext}"
            new_path = os.path.join(subdir, new_name)
            shutil.copyfile(full_path, new_path)

