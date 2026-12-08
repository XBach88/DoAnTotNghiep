"""
file_renamer.py - Xử lý đổi tên tệp
ChainageTag
"""

import os
import shutil


def get_unique_path(dest_path):
    """Nếu file đã tồn tại, thêm _2, _3, ... vào tên"""
    if not os.path.exists(dest_path):
        return dest_path
    base, ext = os.path.splitext(dest_path)
    counter = 2
    while True:
        new_path = f"{base}_{counter}{ext}"
        if not os.path.exists(new_path):
            return new_path
        counter += 1


def rename_file(old_path, new_name):
    """
    Đổi tên file tại chỗ. new_name chỉ là tên file (không phải đường dẫn đầy đủ).
    Trả về (success, new_path_or_error_msg)
    """
    folder = os.path.dirname(old_path)
    new_path = os.path.join(folder, new_name)
    new_path = get_unique_path(new_path)
    try:
        os.rename(old_path, new_path)
        return True, new_path
    except Exception as e:
        return False, str(e)


def copy_to_folder(old_path, dest_folder, new_name):
    """
    Sao chép tệp sang thư mục đích với tên mới. GIỮ NGUYÊN tệp gốc.
    dest_folder: đường dẫn thư mục đích (sẽ tự tạo nếu chưa có)
    new_name: tên file mới (chỉ tên, không phải đường dẫn đầy đủ)
    Trả về (success, dest_path_or_error_msg)
    """
    try:
        os.makedirs(dest_folder, exist_ok=True)
        dest_path = os.path.join(dest_folder, new_name)
        dest_path = get_unique_path(dest_path)
        shutil.copy2(old_path, dest_path)
        return True, dest_path
    except Exception as e:
        return False, str(e)


def get_image_files(folder):
    """Lấy danh sách tất cả file ảnh trong thư mục (không đệ quy)"""
    extensions = {".jpg", ".jpeg", ".png", ".JPG", ".JPEG", ".PNG"}
    files = []
    for f in sorted(os.listdir(folder)):
        if os.path.splitext(f)[1] in extensions:
            files.append(os.path.join(folder, f))
    return files
