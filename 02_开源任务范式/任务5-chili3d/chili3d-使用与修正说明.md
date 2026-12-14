# chili3d 用于东苑食堂一层 CAD 修正 —— 学习与操作记录

## 一、这个项目能干什么

chili3d（github.com/xiangechen/chili3d）是浏览器端开源三维 CAD，TypeScript 编写，把 OpenCascade 几何内核编译成 WebAssembly，用 Three.js 渲染。它把 AI 建模、参数化建模、直接建模放在同一份文档里，共用撤销栈。

- 参数化：特征树（拉伸/旋转/扫描/放样/圆角/布尔/阵列等），2D 草图带约束求解，改一个尺寸下游全部重建。
- 直接建模：对导入的几何体推拉面、圆角、分割、布尔，不需要特征历史。
- 测量：长度、角度、面积、体积。
- 文档：STEP、IGES、BREP、STL 导入导出，IndexedDB 本地保存，完整撤销重做。
- AI 助手：浏览器内直连大模型，读写同一份文档和特征树；另有 `?bridge=` 本地桥接。
- 插件：`?plugin=` 运行时加载。
- 许可证 AGPL-3.0，修改或整体并入会触发 copyleft；C++ WASM 部分是 LGPL-3.0。

## 二、怎么用

1. 最省事：浏览器打开 https://chili3d.com/ （备用 https://chili3d.pages.dev），不用安装。
2. 本地跑：`git clone https://github.com/xiangechen/chili3d.git` → `npm install` → `npm run dev`，打开 http://localhost:8080（建议 Node 24）。
3. 导入图纸：chili3d 原生导入导出的是 STEP / IGES / BREP / STL，**不直接读写 DWG/DXF**。所以 CAD 平面的坐标修正这一步仍需用 DXF 工具完成，再把结果作为参考或转成三维实体进 chili3d。

## 三、结合东苑一层任务的实际做法

底图用一层原建筑平面图（墙 164 段、窗 88 段、门 468 段、柱 2 个，bbox 51.05 × 43.28 m），把学生实采的 21 处一层档口按「西 / 北 / 东 / 南」方位和相邻关系落到平面上，另存一个「实采档口」图层，不改动原墙线。

本目录产出：
- `东苑食堂一层-档口实物位置修正.dxf` —— 修正后的 DXF，可用 ezdxf / LibreCAD / AutoCAD 打开，图层分「0-墙」「0-门窗」「0-柱」「实采档口-营业中」「实采档口-歇业」「档口方位线」。
- `东苑食堂一层-CAD修正截图.png` —— 同比例截图，可直接贴进在线表格。

## 四、需要说清的一点

chili3d 本身不支持 DXF 导入导出，所以「用 chili3d 改 DWG/DXF」这个要求按工具能力做不到原样。实际做法是：用 DXF 工具完成位置修正（本次用 ezdxf），chili3d 用于后续的三维实体编辑与测量。如果老师要求必须看到 chili3d 界面截图，可在 chili3d.com 里新建文档，用「导入 STEP/STL」或手工建一个 51.05 × 43.28 m 的底板 + 柱网，再截图，作为工具使用佐证。
