# autoroco - 辅助的辅助

## 概述

autoroco 是一个基于 pyautogui 的轻量级 Windows 工具，方便洛克王国童心智能辅助程序的使用。

README 25% 是人机写的。

代码是 100% 人机，只不过基本的逻辑一开始是人工实现的。

by dumix

## 要求

- Windows 10 +
- Python 3.7 + 以及相应的：
  - PyAutoGUI (`pip install pyautogui`)
  - opencv-python (`pip install opencv-python`)
- 洛克王国童心智能辅助
- 一个开启了自动登录的QQ电脑客户端

## 快速开始

### 安装环境

1. 安装 Python 并添加系统变量到路径中
   1. 前往 https://www.python.org/downloads/windows/ 选择一个稳定的Python 3.7 + 进行下载
   2. 安装的最后一步（安装完成时），注意勾选“Add Python to PATH”
   3. 若已经安装 Python 但未添加环境变量到 PATH，参考 https://blog.csdn.net/janechel/article/details/134457443 进行添加
2. 安装必要 Python 包，可以通过以下方式（失败请检查环境变量配置）：
   1. 在根目录下运行 CMD :
      1. `pip install -r requirements.txt`
   2. 自行使用 Windows CMD ：
      1. `pip install pyautogui`
      2. `pip install opencv-python`
   3. 运行 `install_autoroco.bat`

### 配置

#### 路径配置

首次运行 `run_autoroco.bat` 时会提示配置信息，直接回车会设置为默认值：

1. exe文件所在目录
   1. 辅助通常所在的目录，如果你在下载后不会对辅助文件进行移动，选择你的QQ默认下载目录
   2. （默认：`C:\Users\用户名\Downloads`）
2. 项目目录
   1. autoroco文件夹的绝对路径
   2. （默认：当前文件所在的目录）
3. 显示QQ窗口所对应的全局快捷键
   1. 如果你不知道这是什么，可以直接使用默认值
   2. （默认：Ctrl+Alt+Z）

配置完成后会自动生成 `autoroco_config.json` 文件。


#### 图像配置

1. 截取**png格式**的以下图片（推荐使用 Windows 截图工具）：
   1. 你在快速登录界面的用户头像
   2. 你登录QQ后的界面中，不会因为消息提醒而发生改变的部分
   3. 你的聊天框中，输入框部分
2. 将上述图片按照对应的命名，替换到 `autoroco/fig/qq` 中。对应：
   1. `qqprofilepic.png`
   2. `qqmenu.png`
   3. `qqmessagebox.png`

#### 其他

1. 你的对应账号的QQ必须设置**自动登录**
2. 在所有配置完成之后，如果没有其他需求。只需要保留程序的以下部分就仍可运行：
   1. autoroco.py
   2. autoroco_config.json
   3. fig目录下的全部图片
   4. run_autoroco.bat （如果你需要开机计划/更方便地启动）

## 文件结构

```
autoroco/
├── autoroco.py              # 主程序
├── run_autoroco.bat        # 运行脚本
├── install_autoroco.bat    # 安装脚本
├── autoroco_config.json    # 配置文件（首次运行生成）
├── autoroco_config.example.json  # 配置示例文件
├── requirements.txt
├── .gitignore
├── fig/                    # 图片资源目录（需要手动创建）
│   ├── main/              # 主程序界面图片
│   └── qq/                # QQ相关界面图片
└── README.md              # 本文件
```

## 配置说明

### 配置文件 (autoroco_config.json)

```json
{
    "DIR": "...",
    "exe_dir": "...",
    "qqshowchathotkey": ["ctrl", "alt", "z"]
}
```

之后也可以进行修改。



## 流程

autoroco 都做了什么：

### 基本流程

1. **检查QQ登录状态**：程序首先检查QQ是否已登录
2. **启动目标程序**：找到最新版本的"童心智能"exe并启动
3. **处理界面交互**：
   - 确认更新
   - 点击开始按钮
   - 选择活动
   - 监控操作状态
4. **异常处理**：
   - 网络断开自动刷新
   - 超时自动重试
   - 错误自动恢复

### 运行方式

1. **标准运行**：双击 `run_autoroco.bat`
2. **命令行运行**：`python autoroco.py`


### 高阶使用和待办

- [ ] 定时启动（你可以设置开机计划）
- [ ] 自动更新
- [ ] 更完备的防掉线
- [ ] 任务完成之后的行动
- [ ] 更加用户友好的截图设置部分
- [x] 以上我都不会自己更新哒！——我自己用着没有bug就行

## 故障排除

### 讨论

#### 联系
想联系我/讨论问题/做出贡献？加Q群 722410434


#### Q&A
1. **图片识别失败** （应该发生的点击没有成功发生/点击的按钮错误）
   - 确保图片分辨率与实际屏幕是对应的，可尝试重新截取屏幕并替换掉程序未能识别的按钮图像（参考fig文件夹中的内容）
     - 通常而言辅助的程序UI图像不需要改变。童心的窗口大小似乎是固定的。
   - 调整识别时的 `confidence` 参数（多数默认为0.95）。经验之谈如下：
     - 对于一部分大小较小的按钮（比如辅助右上角“游戏”），`confidence>0.9` 比较合适，否则很容易点击到其他按钮
     - 对于QQ界面，如果会出现小红点（不能是大范围的红点提示），`0.7<confidence<0.8` 比较合适，如果暗色界面与其他混淆，提高这个值。





## 声明

本作和洛克王国没有关系，也没有和童心有任何合作