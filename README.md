<img src="./assets/dusk.svg" width="100%" alt="Asukayanami · 暮色下的鸟居、稻田与萤火虫">

<h2 align="center">全栈开发　·　AI Agent 工程</h2>

<p align="center">我用 Vue、Spring Boot 和 FastAPI 做应用，也在研究 Agent 的插件热更新与故障恢复。</p>

<p align="center"><a href="https://github.com/Asukayanamii?tab=repositories">全部仓库</a>　·　<a href="https://github.com/Asukayanamii/Asuka-blog">博客源码</a>　·　<a href="https://github.com/Asukayanamii/R-agent">Agent 内核</a></p>

<h3>精选项目　<sub>Selected work</sub></h3>

<p align="center">
  <a href="https://github.com/Asukayanamii/Asuka-blog"><img src="./assets/Asuka-blog.svg" width="388" alt="Asuka-blog · 前后端分离的个人博客 · Vue 管理端预渲染 Markdown · 后端存原文和 HTML，阅读时直取 HTML · Vue 3 · Spring Boot · MySQL"></a>
&ensp;  <a href="https://github.com/Asukayanamii/R-agent"><img src="./assets/R-agent.svg" width="388" alt="R-agent · Agent 插件热更新 · 执行图在新回合开始时切换 · 进行中的回合继续使用原版本 · Python · LangGraph · FastAPI"></a>
</p>

<p align="center">
  <a href="https://github.com/Asukayanamii/campus-equipment-mgr"><img src="./assets/campus-equipment-mgr.svg" width="388" alt="campus-equipment-mgr · 校园设备借还与维修 · 归还时加行锁，拦截重复提交 · 损坏设备在同一事务内生成维修单 · FastAPI · SQLAlchemy"></a>
&ensp;  <a href="https://github.com/Asukayanamii/arcbench-agent"><img src="./assets/arcbench-agent.svg" width="388" alt="arcbench-agent · 模型调用的故障恢复 · 模型断流时限次退避重试 · 已有输出后，普通错误不触发重试 · Python · asyncio · ARC-Bench"></a>
</p>

<p align="center">
  <a href="https://github.com/Asukayanamii/history-atlas"><img src="./assets/history-atlas.svg" width="388" alt="history-atlas · 历史沙盘的渐进迁移 · Vue 挂载后再启动原有沙盘引擎 · 三个历史时期共用一套数据接口 · Vue 3 · Vite · Three.js"></a>
&ensp;  <a href="https://github.com/Asukayanamii/AgriCoopPathManagement"><img src="./assets/AgriCoopPathManagement.svg" width="388" alt="AgriCoopPathManagement · 农田车机协同调度 · Java 通过 JNI 调用 C++ 路径规划 · 小车到达后再计算无人机巡航路线 · Spring Boot · JNI · C++"></a>
</p>

<h3>从源码看设计　<sub>Engineering notes</sub></h3>

<details>
<summary><b>文章发布</b>　为什么把 Markdown 解析放在保存时？</summary>
<p>管理端用 markdown-it 和 KaTeX 把 Markdown 转成 HTML。Spring Boot 同时保存原文和渲染结果，阅读接口只查 HTML。渲染规则变更后，可以批量重建旧文章的 HTML，保留原文和更新时间。</p>
<p><a href="https://github.com/Asukayanamii/Asuka-blog/blob/95014598096465e8c05492c4c58870d2db6b3c13/frontend/src/views/admin/articles/Form.vue#L115-L124">保存时渲染</a> · <a href="https://github.com/Asukayanamii/Asuka-blog/blob/95014598096465e8c05492c4c58870d2db6b3c13/frontend/src/utils/markdown.js#L11-L43">解析规则</a> · <a href="https://github.com/Asukayanamii/Asuka-blog/blob/95014598096465e8c05492c4c58870d2db6b3c13/backend/src/main/resources/mapper/ArticleMapper.xml#L19-L67">读写 SQL</a> · <a href="https://github.com/Asukayanamii/Asuka-blog/blob/95014598096465e8c05492c4c58870d2db6b3c13/frontend/src/views/admin/articles/List.vue#L78-L102">批量重建</a></p>
</details>

<details>
<summary><b>执行图切换</b>　插件更新后，进行中的对话用哪张图？</summary>
<p>新图先进入待切换状态。回合开始时领取执行图版本，已经开始的回合保留原版本。回收旧图时跳过仍有回合占用的版本，恢复中断前还会核对节点是否存在。</p>
<p><a href="https://github.com/Asukayanamii/R-agent/blob/499dc41cac8053cf03df666f25da229f0f8bc3c5/app/harness/versions.py#L53-L95">版本租约</a> · <a href="https://github.com/Asukayanamii/R-agent/blob/499dc41cac8053cf03df666f25da229f0f8bc3c5/tests/harness/test_versions.py#L21-L81">并发与回收测试</a></p>
</details>

<details>
<summary><b>归还事务</b>　用户点了两次归还，会多出一张维修单吗？</summary>
<p>先锁定借用记录并检查归还状态，再锁定设备。正常归还让设备重新可借，损坏归还会创建报修记录和待派工单。状态变更与操作日志放在同一个事务里。</p>
<p><a href="https://github.com/Asukayanamii/campus-equipment-mgr/blob/159b557a1e96ac6abeb5504d07bee46e1e057f80/backend/app/service/borrow_record_service.py#L142-L221">归还事务</a> · <a href="https://github.com/Asukayanamii/campus-equipment-mgr/blob/159b557a1e96ac6abeb5504d07bee46e1e057f80/backend/tests/test_api_contract_and_flow.py#L569-L612">报废与非法归还测试</a></p>
</details>

<details>
<summary><b>断流处理</b>　模型已经输出了一半，还要重试吗？</summary>
<p>每次调用都记录是否收到过内容。确认是流中断时允许有限次退避重试。若已输出内容又遇到普通错误，则把异常交给上层处理，减少重复输出。</p>
<p><a href="https://github.com/Asukayanamii/arcbench-agent/blob/fcc146e5ed3bf5ee9991220560509e07adb792cf/my_agent/app/agent/retry.py#L315-L345">重试决策</a> · <a href="https://github.com/Asukayanamii/arcbench-agent/blob/fcc146e5ed3bf5ee9991220560509e07adb792cf/_test_stall_recovery.py#L90-L161">模拟断流测试</a></p>
</details>

<details>
<summary><b>沙盘迁移</b>　把旧沙盘迁到 Vue，怎样避免改坏交互？</summary>
<p>保留引擎依赖的元素 ID 和操作标记，等 Vue 挂载完成再动态导入引擎。隋唐、五代和宋朝的事件、素材与地形数据从统一入口传给沙盘。</p>
<p><a href="https://github.com/Asukayanamii/history-atlas/blob/40771481c3706776466e3c6f74d24f62f0e2bae8/frontend/src/App.vue#L258-L265">挂载时机</a> · <a href="https://github.com/Asukayanamii/history-atlas/blob/40771481c3706776466e3c6f74d24f62f0e2bae8/frontend/src/data/index.js#L5-L21">数据聚合</a> · <a href="https://github.com/Asukayanamii/history-atlas/blob/40771481c3706776466e3c6f74d24f62f0e2bae8/frontend/src/engine/main.js#L6-L26">引擎入口</a></p>
</details>

<details>
<summary><b>车机调度</b>　为什么要把小车和无人机的规划分开？</summary>
<p>小车按路网抵达作业区。后端用 JNI 调用路径规划模块，小车到达后再用任务簇中心作为无人机起点，按巡回路线访问任务点。</p>
<p><a href="https://github.com/Asukayanamii/AgriCoopPathManagement/blob/3f0e0d3f4f02434e00de9e9a0193363d36c2794a/backend/ACP-server/src/main/java/com/agripath/service/ExecuteService.java#L128-L164">小车规划</a> · <a href="https://github.com/Asukayanamii/AgriCoopPathManagement/blob/3f0e0d3f4f02434e00de9e9a0193363d36c2794a/backend/ACP-server/src/main/java/com/agripath/service/ExecuteService.java#L168-L208">无人机路线</a> · <a href="https://github.com/Asukayanamii/AgriCoopPathManagement/blob/3f0e0d3f4f02434e00de9e9a0193363d36c2794a/frontend/src/views/map/MapPreprocess.vue#L447-L515">前端执行流程</a></p>
</details>

<h3>过去一年的贡献　<sub>Activity</sub></h3>

<img src="./assets/calendar.svg" width="100%" alt="过去一年按周排列的 GitHub 贡献日历，一条小蛇沿有贡献的日期穿行">

<img src="./assets/horizon.svg" width="100%" alt="">
