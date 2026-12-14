# ImageShrink · Batch image converter

Resize photos and export optimized WebP, JPEG or PNG copies.

![ImageShrink worked example](example.png)

**[Download for Windows x64](https://github.com/OrbitLoom27/ImageShrink-Batch/releases/latest/download/ImageShrink-v1.0.0-windows-x64.zip)** · [中文使用说明](#中文使用说明) · [Custom work on Ko-fi](https://ko-fi.com/quietloopscripts/commissions) · [All five tools](#more-tools)

## Quick start

1. Extract the ZIP and open `ImageShrink.exe`. This is an unsigned Windows build. You can also run the Python source below.
2. Select a folder containing your sample files. Only top-level files are processed. Dot-prefixed files, symbolic links and Office lock files are skipped.
3. Choose your options and select **Preview**. Check the proposed results.
4. Select **Create output** and confirm.

Each run writes to a separate folder inside the input folder. Originals are unchanged. If a run fails, check the reported output folder for partial results. Use trusted files and start with a small sample.

## How it works

Reads single-frame JPEG, PNG, WebP, BMP and TIFF. Honors EXIF rotation and never upscales. JPEG uses a white background for transparency. PNG and WebP retain alpha. Metadata is not copied. Quality applies to JPEG and WebP. Outputs can be larger than already optimized sources. Not intended for color-critical archival work.

The app works locally. It has no upload step, account requirement or analytics.

## Python and command line

Use Python 3.12 with Tk for the desktop interface. On Linux you may need your distribution's `python3-tk` package. Run these commands from the repository folder in an activated virtual environment.

```sh
python -m pip install -r requirements.txt
python app.py
```

For the command line, replace `./sample` with your folder. The first command is a preview. The second performs the operation.

```sh
python app.py "./sample" --format webp --edge 1600 --quality 82
python app.py "./sample" --format webp --edge 1600 --quality 82 --apply
python app.py --help
python -m unittest -v
```

## Custom work

[Request a custom Python script](https://ko-fi.com/quietloopscripts/commissions?commissionAlias=99340f4564) · [Ask for a Python bug-fix quote](https://ko-fi.com/quietloopscripts/commissions?commissionAlias=ab3c295acc)

Send a short example of the input and expected output on Ko-fi before ordering. Use made-up data and remove any secrets. Please keep private files out of public GitHub issues.

## 中文使用说明

[下载 Windows 64 位版](https://github.com/OrbitLoom27/ImageShrink-Batch/releases/latest/download/ImageShrink-v1.0.0-windows-x64.zip)，解压后双击 `ImageShrink.exe`。界面为英文。点击 Browse 选择文件夹，再点 Preview 预览，核对后点击 Create output 并确认。只处理当前目录，不递归。程序在本地运行，无需登录。

支持单帧 JPEG、PNG、WebP、BMP 和 TIFF，自动纠正 EXIF 方向，不放大小图。转 JPEG 时透明处填白，PNG 和 WebP 保留透明度。不复制元数据。质量参数仅作用于 JPEG 和 WebP。已压缩的图片可能转出更大，不用于专业色彩存档。

每次运行会在输入目录内创建独立输出目录，保留原文件。若运行中断，请检查输出目录中是否有未完成的文件。请使用可信输入，先用小样测试。

[需要其他功能？在 Ko-fi 联系我](https://ko-fi.com/quietloopscripts/commissions)

## More tools

[BatchRename](https://github.com/OrbitLoom27/BatchRename-Preview) · [SheetMerge](https://github.com/OrbitLoom27/SheetMerge-Excel-CSV) · [PDF BatchKit](https://github.com/OrbitLoom27/PDF-BatchKit) · [FolderSort](https://github.com/OrbitLoom27/FolderSort-Preview)

## Release verification

Windows v1.0.0 ZIP SHA-256

`3a2b619dd4f84b46aeff964531b81e0e193ad911f43c32e3dd68ef9baf001741`
