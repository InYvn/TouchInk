# TouchInk · 屏幕批注

在平板上分多页标注，按缩略图找回标记。框选手写摘录，可在本机取字、校对和复制。

![屏幕批注界面](docs/preview.png)

## 在 Mac 上安装

1. 打开支持在线安装此插件的 [Mipad DP Touch](https://github.com/InYvn/mipad-dp-touch) 2.5.0 或更高版本。
2. 进入「扩展」→「全部」，找到「屏幕批注」，点「安装」。核对来源为 `InYvn/TouchInk`，确认「下载并安装」。
3. 点「打开」。以后从同一张卡片点「更新」，也能从菜单栏的「插件」打开或收起。

插件在宿主内运行，独立发布版本。安装和更新由宿主完成，无需手动下载文件或更换平板模块。

## 试一试

打开「屏幕批注」，在平板上写几笔，换页后继续标记。可把全部页面保存为笔迹文件，或只导出当前页的透明 PNG。

需开启桥接并识别平板。镜像时两块屏幕都会看见批注。退出前请保存要保留的笔迹。

## 数据与权限

只覆盖平板可用画面。可保存全部笔迹或导出透明 PNG。取字只处理选中的画笔笔迹。主动复制时写入本机剪贴板。不截屏。

## 开发与发布

使用 Python 3.10 或更高版本。构建和基础测试只依赖标准库，运行界面需要宿主提供的 macOS 环境和插件 API。

```sh
python3 -m unittest discover -s tests
python3 tools/make_plugin_zip.py
```

本仓库已包含所需模块和资源。更改版本时，同步修改 [plugin.json](plugin/plugin.json) 和 [入口模块](plugin/touchink_plugin/__init__.py) 中的 `VERSION`，更新[版本记录](CHANGELOG.md)，再运行上述命令。

为对应提交创建 `vX.Y.Z` 的正式 GitHub Release，上传 `dist/touchink-plugin-X.Y.Z.zip`，将构建命令输出的文件名及 SHA-256 整行写入发布说明。宿主按仓库、版本、文件名和摘要核对安装包。

代码最初来自 [Mipad DP Touch](https://github.com/InYvn/mipad-dp-touch/tree/8424a6f7c47de86c1cc4d7847a5414c9ad98bd0c/plugins/touchink)，按 [MIT 许可证](LICENSE) 开源。
