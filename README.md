# 地理信息系统课程设计

福建九地市研究区制图。此仓库当前保存可复现的 **a/b 水系统一修订代码** 和核查记录；完整历史源码包尚待恢复，不能将本仓库当前状态视为全部课程设计源码已归档。

## 已核查的水系差异

原 v7 的 a 图选取长江、黄河；b 图额外选取淮河和黑龙江。因此 b 图中部出现第三条明显蓝线（淮河），东北图缘还可能显示黑龙江局部。投影不是这项差异的原因。原数据把每条河分成多个记录，线段数量不能视为河流数量。

本次将 a/b 统一为长江、黄河。b 图移除淮河2段、黑龙江6段，保留长江5段、黄河5段。a 图像素保持原样。预览保留原图的字体和坐标标注，只替换移除河流所覆盖的少量像素。

![a/b 水系统一预览](docs/preview.png)

## 复现

从[已保存的 v7 原图包](https://chatgpt.com/library?file_id=libfile_fde3_f-359e496530e48191b79907182279ad61_3ace284de0b881919f5a269007a97944&account_id=personal)中解压 `Fujian_ABC_v7.svg` 和 `Fujian_ABC_v7.png` 到 `inputs/`。脚本校验 SVG 的确切 SHA-256，防止错改其他版本。

```sh
npm install
python3 scripts/unify_rivers.py
node scripts/render_ab.cjs
```

`outputs/Fujian_AB_rivers_unified.svg` 为可编辑 a/b 图；PNG保留原版中文宋体、英文 Times New Roman 的已渲染像素。`outputs/river_audit.json` 记录筛选和像素检查结果。原始完整图与字体声明保留在输入 SVG；此处不交付含旧市界的完整 c 图。

## 原工程及历史代码归档状态

上一 Windows 环境已生成完整归档：`D:\workspace\GIS_Course_Design_Code_Data_20261201.zip`。当前环境无法访问该电脑；尚未将此文件成功提交到 GitHub。收到此包后，需补齐历史绘图脚本、教师九市面数据和其余空间数据，并重新执行市界修复。

上一环境完成的市界审计记录为：教师九市共有15对相邻市共界；通过稳健交集修复龙岩—漳州等漏绘边界，端点检查无悬空。该修正版尚未在当前环境恢复，不能用 v7 的旧 c 图替代。

本次核查不修改原 MXD、Word 或教师数据。第三方空间数据与底图沿用其原始权利；本仓库不授予第三方素材新的许可。
