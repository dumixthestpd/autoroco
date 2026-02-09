import pyautogui as pg
import subprocess
import json
import time
import re
from contextlib import contextmanager
from typing import Union
from pathlib import Path


pg.PAUSE = 0.5

# 配置文件名
CONFIG_FILE = "autoroco_config.json"

def get_user_input(prompt, default=None, required=False):
    """获取用户输入"""
    if default:
        user_input = input(f"{prompt} (按回车为默认: {default}): ").strip()
        if not user_input:
            return default
    else:
        user_input = input(f"{prompt}: ").strip()
        while required and not user_input:
            print("此项为必填项!")
            user_input = input(f"{prompt}: ").strip()

    return user_input

def create_default_config():
    """创建默认配置文件"""
    print("=" * 60)
    print("首次运行配置向导")
    print("=" * 60)

    # 获取必要配置
    exe_dir = get_user_input(
        "请输入exe文件所在目录",
        default=str(Path.home() / "Downloads"),
        required=True
    )

    # 可选配置
    dir_path = get_user_input(
        "请输入项目数据目录",
        default=str(Path.cwd())
    )

    print("\n快捷键配置 (按回车使用默认值):")
    hotkey_str = get_user_input(
        "QQ显示聊天窗口热键 (用逗号分隔，如: ctrl,alt,z)",
        default="ctrl,alt,z"
    )
    qqshowchathotkey = [k.strip().lower() for k in hotkey_str.split(",")]

    # 构建配置字典
    config = {
        "DIR": dir_path,
        "exe_dir": exe_dir,
        "qqshowchathotkey": qqshowchathotkey
    }

    # 保存配置
    try:
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=4, ensure_ascii=False)
        print(f"\n✅ 配置已保存到: {CONFIG_FILE}")
        print("=" * 60)
        return config
    except Exception as e:
        print(f"❌ 配置保存失败: {e}")
        return None

def load_config():
    """加载配置文件，如果不存在则创建"""
    config_path = Path(CONFIG_FILE)

    if config_path.exists():
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            print(f"✅ 已加载配置文件: {CONFIG_FILE}")

            # 验证必要配置项
            required_keys = ["DIR", "exe_dir", "qqshowchathotkey"]
            missing_keys = [key for key in required_keys if key not in config]

            if missing_keys:
                print(f"⚠️  配置文件缺少必要项: {missing_keys}")
                print("请重新配置...")
                config = create_default_config()
                if not config:
                    raise ValueError("配置创建失败")

            return config
        except Exception as e:
            print(f"❌ 配置文件加载失败: {e}")
            print("请重新配置...")
            config = create_default_config()
            if not config:
                raise ValueError("配置创建失败")
            return config
    else:
        print("⚠️  首次运行，需要创建配置文件")
        config = create_default_config()
        if not config:
            raise ValueError("配置创建失败")
        return config

# 加载配置
try:
    CONFIG = load_config()
except ValueError as e:
    print(f"❌ {e}")
    print("程序无法继续运行，请检查配置。")
    exit(1)

# 从配置中获取值
DIR = Path(CONFIG["DIR"])
exe_dir = Path(CONFIG["exe_dir"])
qqshowchathotkey = CONFIG["qqshowchathotkey"]

# 验证并创建必要目录
if not DIR.exists():
    print(f"⚠️  配置的DIR不存在，尝试创建: {DIR}")
    try:
        DIR.mkdir(parents=True, exist_ok=True)
        print(f"✅ 目录已创建: {DIR}")
    except Exception as e:
        print(f"❌ 目录创建失败: {e}")
        print("使用当前工作目录")
        DIR = Path.cwd()

if not exe_dir.exists():
    print(f"❌ exe目录不存在: {exe_dir}")
    exe_dir = None

def pic(belonging, name, /, endswith='png'):
    """获取图片路径"""
    # 确保fig目录存在
    fig_dir = DIR / 'fig' / belonging
    if not fig_dir.exists():
        print(f"⚠️  图片目录不存在: {fig_dir}")
        # 尝试创建目录
        try:
            fig_dir.mkdir(parents=True, exist_ok=True)
            print(f"✅ 已创建目录: {fig_dir}")
        except Exception as e:
            print(f"❌ 目录创建失败: {e}")

    file_path = fig_dir / f"{name}.{endswith}"

    if not file_path.exists():
        print(f"❌ 图片不存在：{file_path}")
        return None
    if not file_path.is_file():
        print(f"❌ 路径不是文件：{file_path}")
        return None

    return str(file_path)

def find_latest_exe():
    """在指定目录下找到标题存在"童心智能"且版本号最大的exe文件"""
    if not exe_dir:
        print("❌ exe目录未配置或不存在")
        return None

    print(f"🔍 在目录 {exe_dir} 中搜索exe文件...")

    # 匹配包含"童心智能"的exe文件，并提取版本号
    exe_files = []
    version_pattern = re.compile(r'童心智能.*?[vV]er?[sS]?[iI]?o?n?[ _]?(\d+)\.(\d+)\.(\d+)')

    try:
        for file in exe_dir.glob("*.exe"):
            match = version_pattern.search(file.name)
            if match:
                version_tuple = tuple(map(int, match.groups()))
                exe_files.append((version_tuple, file))
    except Exception as e:
        print(f"❌ 搜索exe文件时出错: {e}")
        return None

    if not exe_files:
        print("❌ 未找到包含'童心智能'的exe文件")
        print(f"请确保在目录 {exe_dir} 中存在类似'童心智能辅助公测版Ver7.7.1.exe'的文件")
        return None

    # 按版本号排序（降序）
    exe_files.sort(key=lambda x: x[0], reverse=True)

    latest_version, latest_file = exe_files[0]
    print(f"✅ 找到最新版本: Ver{latest_version[0]}.{latest_version[1]}.{latest_version[2]} - {latest_file.name}")

    return str(latest_file)

# 获取exe路径
exepath = find_latest_exe()

closehotkey: str = ['alt', 'f4']
qqsearchwindow: list[str] = ['win']
qqopensequence: list[str] = ['q', 'q', 'enter']

stopbutton: list[str] = [
    pic('main', 'stop'),
    pic('main', 'stop2')
]
startbutton: list[str] = [
    pic('qq', 'qqmenu'),
    pic('qq', 'qqmessagebox')
]
nointernet: list[str] = [
    pic('main', 'nointernet'),
    pic('main', 'nointernet1')
]

class TimeOut(Exception):
    pass

class PicNotFound(TimeOut):
    pass

class MaxRetries(Exception):
    pass

@contextmanager
def timeout_context(timeout, interval=0.1, ra=True):
    start_time = time.time()

    def should_continue():
        return time.time() - start_time < timeout

    def check_point():
        if not should_continue():
            raise TimeoutError()
        return should_continue()

    try:
        time.sleep(interval)
        yield check_point
    except TimeoutError as e:
        if ra:
            raise TimeoutError() from e
        print("已超时")
    finally:
        pass

def verify_img(verification_images:Union[list[str], str], timeout=5, interval=0.2, confidence=0.95) -> Union[str, None]:
    '''pyautogui.locateOnScreen'''
    print(f"正在查找图片: {verification_images}")
    if isinstance(verification_images, str):
        verification_images = [verification_images]

    start_time = time.time()
    attempts = 0

    while time.time() - start_time < timeout:
        attempts += 1
        for img in verification_images:
            try:
                if pg.locateOnScreen(img, confidence=confidence):
                    print(f"找到图片: {img}")
                    return img
            except Exception as e:
                pass

        if attempts % 5 == 0:
            print(f"尝试中... (已等待 {int(time.time() - start_time)} 秒)")

        time.sleep(interval)

    print(f"未找到图片: {verification_images}")
    return None

def waitNclick(img: Union[list[str], str], waitfor=5, confidence=0.95, **kwargs) -> bool:
    '''pyautogui.locateOnScreen'''
    print(f"等待并点击: {img}")

    try:
        with timeout_context(waitfor) as check:
            while check():
                i = verify_img(img, confidence=confidence, **kwargs)

                if i:
                    try:
                        posi = pg.locateOnScreen(i, confidence=confidence, **kwargs)
                        if posi:
                            pg.click(pg.center(posi))
                            print(f"已点击: {img} 中的 {i}")
                            return True
                    except pg.ImageNotFoundException:
                        pass
                else:
                    print("找不到图片")
    except TimeoutError:
        pass
    return False

def checkqqlogin(hkey:list[str]=None, retries=0, max_retries=3, boot_time=10, **kwargs) -> bool:
    print(f"检查QQ登录状态 (尝试 {retries+1}/{max_retries+1})")
    if retries > max_retries:
        return False

    hkey = hkey or qqshowchathotkey
    pg.hotkey(*hkey)

    if verify_img(startbutton, timeout=1, **kwargs):
        print("QQ界面已打开")
        pg.hotkey(*closehotkey)
        return True

    print("尝试启动QQ")
    pg.hotkey(*qqsearchwindow)
    for k in qqopensequence:
        pg.press(k)

    try:
        with timeout_context(boot_time) as check:
            while not verify_img(startbutton, timeout=1, **kwargs):
                if not check():
                    break
            # 成功找到QQ界面
            pg.hotkey(*closehotkey)
            return True
    except TimeoutError:
        return checkqqlogin(hkey, retries+1, max_retries)

def refresh(retries=0, max_retries=3, **kwargs):
    print("执行刷新操作")
    if retries >= max_retries:
        raise TimeoutError
    if 'confidence' not in kwargs.keys():
        kwargs['confidence'] = 0.7
    waitNclick(pic('main', 'game'), **kwargs)
    waitNclick(pic('main', 'refresh'), **kwargs)
    if verify_img(nointernet, **kwargs):
        refresh(retries+1, **kwargs)

def profilepic_login(indv_timeout=12, retries=0, max_retires=3, **kwargs) -> bool:
    print(f"尝试使用头像快速登录 (尝试 {retries+1}/{max_retires+1})")
    if retries > max_retires:
        pg.hotkey(*closehotkey)
        return False

    if waitNclick(pic('qq', 'qqprofilepic'), waitfor=indv_timeout, **kwargs):
        if verify_img(nointernet, **kwargs):
            refresh()
            return profilepic_login(indv_timeout, retries+1, max_retires, **kwargs)
        return True
    else:
        return profilepic_login(indv_timeout, retries+1, max_retires, **kwargs)

@contextmanager
def opened(exepath):
    if not exepath:
        print("❌ 未找到exe文件，无法启动程序")
        yield
        return

    print(f"启动程序: {exepath}")
    exeprocess = None
    try:
        exeprocess = subprocess.Popen([exepath])
        yield
    finally:
        if exeprocess is not None and exeprocess.poll() is None:
            print("关闭程序")
            exeprocess.terminate()

class QQNotLogin(Exception):
    pass

class EXENotOpen(Exception):
    pass

def main():
    print(waitNclick(pic('qq', 'qqprofilepic'), confidence=0.99))
    print("等待服务器加载")
    while not verify_img(pic('main', 'serverentry'), timeout=1):
        pass

    print("等待服务器加载完成")
    while verify_img(pic('main', 'serverloading'), timeout=1):
        pass

    print(waitNclick(pic('main', 'serverentry')))

    print("再次等待服务器加载完成")
    while verify_img(pic('main', 'serverloading'), timeout=1):
        pass

    print(waitNclick(pic('main', 'startact')))

    print("步骤 5: 监控网络状态")
    while not verify_img(pic('main', 'finish'), timeout=3):
        print("休息2min")
        time.sleep(120)
        print(waitNclick(pic('main', 'back2focus'), waitfor=5))
        print(waitNclick(pic('main', 'networkclosed'), waitfor=5))
        if verify_img(pic('main', 'networkclosed'), timeout=5):
            waitNclick(pic('main', 'stop'))
            refresh()
            main()

    print(waitNclick(stopbutton, confidence=0.95))
    time.sleep(15)

if __name__ == '__main__':
    print("=" * 60)
    print("自动流程配置信息")
    print("=" * 60)
    print(f"项目目录 (DIR): {DIR}")
    print(f"exe搜索目录: {exe_dir if exe_dir else '未配置'}")
    print(f"QQ显示聊天热键: {qqshowchathotkey}")
    print(f"找到的exe文件: {exepath if exepath else '未找到'}")
    print("=" * 60)

    print("开始执行自动流程")

    print("步骤 1: 检查QQ登录状态")
    if checkqqlogin(confidence=0.7):
        print("QQ登录检查通过")
    else:
        raise QQNotLogin("QQ登录失败")

    if not exepath:
        raise EXENotOpen("未找到可执行的exe文件")

    with opened(exepath):
        print("步骤 3: 处理更新确认和开始按钮")
        print(waitNclick(pic('main', 'updateconfirm'), waitfor=5))
        print(waitNclick([pic('main', 'open'), pic('main', 'continueuse')], waitfor=5))

        print("步骤 4: 执行主要操作流程")
        print(waitNclick(pic('main', 'activities')))
        print(waitNclick(pic('main', 'select')))
        main()

    print("自动流程执行完成")
    print("=" * 60)