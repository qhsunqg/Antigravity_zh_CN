# coding: utf-8
import os
import shutil
import stat

APP_DIR = os.path.join(os.getenv('LOCALAPPDATA', ''), 'Programs', 'antigravity')
RESOURCES_DIR = os.path.join(APP_DIR, "resources")
ASAR_PATH = os.path.join(RESOURCES_DIR, "app.asar")
DISABLED_PATH = ASAR_PATH + ".disabled"
UNPACKED_APP_DIR = os.path.join(RESOURCES_DIR, "app")
TARGET_VERSION = "2.41.2"

def _handle_remove_readonly(func, path, exc_info):
    try:
        os.chmod(path, stat.S_IWRITE)
        func(path)
    except Exception:
        pass

def get_installed_version():
    try:
        pkg_path = os.path.join(UNPACKED_APP_DIR, "package.json")
        if os.path.exists(pkg_path):
            import json
            with open(pkg_path, "r", encoding="utf-8") as f:
                return json.load(f).get("version", TARGET_VERSION)
        target_asar = ASAR_PATH if os.path.exists(ASAR_PATH) else DISABLED_PATH
        if os.path.exists(target_asar):
            import struct, json
            with open(target_asar, 'rb') as f:
                data = f.read(16)
                magic, size, u1, header_size = struct.unpack('<4I', data)
                header = json.loads(f.read(header_size).decode('utf-8'))
                info = header.get('files', {}).get('package.json')
                if info:
                    f.seek(8 + size + int(info['offset']))
                    return json.loads(f.read(int(info['size'])).decode('utf-8')).get("version", TARGET_VERSION)
    except Exception:
        pass
    return TARGET_VERSION

def restore():
    ver = get_installed_version()
    print("=======================================================")
    print(f"          Antigravity v{ver} 桌面端 纯净版还原工具")
    print("=======================================================")
    print("\n正在为您关闭 Antigravity 程序...")
    os.system("taskkill /F /IM Antigravity.exe >nul 2>&1")

    restored = False

    if os.path.exists(DISABLED_PATH):
        print("\n[执行] 找到已禁用的原始语言包: app.asar.disabled")
        print("正在恢复官方原版核心...")
        if os.path.exists(ASAR_PATH):
            try:
                os.remove(ASAR_PATH)
            except Exception as e:
                print(f"[错误] 无法删除当前的 app.asar: {e}")
                return

        try:
            os.rename(DISABLED_PATH, ASAR_PATH)
            print("[成功] 语言包已恢复: app.asar.disabled -> app.asar")
            restored = True
        except Exception as e:
            print(f"[错误] 恢复文件时出错: {e}")
            return

    # 清理解包的汉化目录以确保完全加载官方原版 app.asar
    if os.path.exists(UNPACKED_APP_DIR):
        print("[执行] 正在清理解包的汉化目录...")
        try:
            shutil.rmtree(UNPACKED_APP_DIR, onerror=_handle_remove_readonly)
            print("[成功] 已清理解包目录 (resources/app)")
            restored = True
        except Exception as e:
            print(f"[警告] 清理解包目录失败: {e}")

    if restored:
        print("\n=======================================================")
        print(f"  还原成功！正在为您自动启动纯净版 Antigravity v{ver}...")
        print("=======================================================")
        exe_path = os.path.join(APP_DIR, "Antigravity.exe")
        if os.path.exists(exe_path):
            os.startfile(exe_path)
    else:
        print("\n[状态] 未发现已禁用的语言包 (app.asar.disabled) 或解包目录。")
        print("软件当前已经是官方纯净版状态。")
        print("=======================================================")

if __name__ == "__main__":
    try:
        restore()
    except KeyboardInterrupt:
        print("\n\n[提示] 用户取消操作。")
    except Exception as e:
        print(f"\n[错误] 执行过程中出现异常: {e}")
        print("\n如果问题持续，请访问 GitHub 提交 Issue:")
        print("https://github.com/qhsunqg/Antigravity_zh_CN/issues")
        input("\n按任意键退出...")
        raise
