import os
import shutil

train_root = "data/tiny-imagenet-200/train"

for class_id in os.listdir(train_root):
    class_dir = os.path.join(train_root, class_id)
    images_dir = os.path.join(class_dir, "images")

    if not os.path.isdir(images_dir):
        continue

    for img_name in os.listdir(images_dir):
        src = os.path.join(images_dir, img_name)
        dst = os.path.join(class_dir, img_name)
        shutil.move(src, dst)

    # 删除空的 images 目录
    os.rmdir(images_dir)

print("Training set reorganized successfully.")
