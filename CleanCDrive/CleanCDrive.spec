# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['CleanCDrive.pyw'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    # PIL 只有开发时 --selftest 截图会用到，成品里不需要（省 6 MB）
    # tkinter.test 是 Tk 自带的测试包，运行时用不到
    excludes=['PIL', 'Pillow', 'numpy', 'tkinter.test'],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='CleanCDrive',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['app.ico'],
    # 嵌入 requestedExecutionLevel=requireAdministrator 的清单：
    # 双击就直接弹 UAC，不用先看界面上那条黄色提示再去点「以管理员身份重启」
    uac_admin=True,
)
