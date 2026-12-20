# 什么时候慢一步就来不及了？

[English](REALTIME.md) · [案例库](README.zh-CN.md) · [交互专题 ↗](https://wanli-lee.github.io/awesome-skydive/realtime.html?lang=zh) · [有 X 视频的任务 · 107](https://wanli-lee.github.io/awesome-skydive/realtime.html?lang=zh&medium=x#inspect) · [并行操作、条件记忆与预判](https://wanli-lee.github.io/awesome-skydive/realtime.html?lang=zh&skill=focus#inspect) · [真实业务 · 8](https://wanli-lee.github.io/awesome-skydive/realtime.html?lang=zh&track=field&result=match#inspect)

光点会移走，撤销按钮会消失，人也会临时改口。看每条时找三件事。新信号何时出现，助手接下来做了什么，慢一步会怎样。

## 同一个模型，两种时间约束

Endless Frontier 在每个任务里用两种界面各跑了一次 GPT-6.1 Terra。样本很小，不能外推总体速度。X 需手动拖到标记时间。

| 任务 | Skydive | Computer Use | 看哪里 |
|---|---|---|---|
| [12 个移动光点 · 30 秒 · 0:37](https://x.com/frontieradvance/status/2132921635447697756) | 命中 7 次 · 误点 9 次 | 命中 0 次 · 误点 2 次 | 看 0:41 的第 4 个光点。Skydive 在局内 10.544 秒点中，Computer Use 晚了 624 毫秒，点在了空处。0:45 的平均 1,238 毫秒只算命中。 |
| [同一乱序的魔方 · 会停下来等人 · 1:58](https://x.com/frontieradvance/status/2133215582895894634) | 170 步 · 4:52.514 | 170 步 · 4:49.116 | 看 1:58 的结算，两边的 Terra 都用了 170 步，Computer Use 快了 3.398 秒。另一个 40 步解开的模型是 Astra Ultra。 |

## 逐步看原片

| 能力与演示 | 原片中的关键时刻 | 时机有什么影响 |
|---|---|---|
| [预测性操作](#predict) · 对照<br>[当游戏时钟可以暂停](https://x.com/sir_lemmings/status/2133235458645836033) · [`SD-1219`](data/CASES-1001-1250.zh-CN.md#sd-1219) | [6:50](https://x.com/sir_lemmings/status/2133235458645836033) 同一关显示 11/11，累计失败 73 次。 → [7:08](https://x.com/sir_lemmings/status/2133235458645836033) 第 6 关，暂停在 09:37.448。 → [7:14](https://x.com/sir_lemmings/status/2133235458645836033) 录像过去六秒，游戏计时没有变。 | 分别在允许暂停和禁用暂停时测试。单独记录现实耗时、游戏运行时间和暂停次数。 |
| [预测性操作](#predict) · 符合条件<br>[把提前到位和按准节拍分开看](https://x.com/masayan_ai_hack/status/2133472637607354796) · [`SD-1217`](data/CASES-1001-1250.zh-CN.md#sd-1217) | [0:09](https://x.com/masayan_ai_hack/status/2133472637607354796) 0:09.15 指针已换到中键。音符经过指针，0:09.77 中键出现红叉。 → [0:22](https://x.com/masayan_ai_hack/status/2133472637607354796) 0:22.66 光标在左侧，0:22.74 已切到右侧粉色音符下方。0:22.91 连击从 13 升到 14。 → [0:26](https://x.com/masayan_ai_hack/status/2133472637607354796) 上方为 11 次完美、14 次良好、24 次漏拍。下方依次为 5、3、41。 | 重放时改变一个音符的下落速度或轨道，看指针何时改向。把提前误按和准确命中分开计分。 [作者在 YouTube 发布的同一轮音游对比 ↗](https://www.youtube.com/watch?v=VY01vFvzZG8&t=18s) |
| [人机同时操作](#together) · 符合条件<br>[先认清两个角色，再看谁在动](https://x.com/sashimisoba/status/2134251288179437876) · [`SD-1216`](data/CASES-1001-1250.zh-CN.md#sd-1216) | [0:21](https://x.com/sashimisoba/status/2134251288179437876) 0:21.5 房间列出两名玩家，录制这一端的名字是 Skydive。 → [0:34](https://x.com/sashimisoba/status/2134251288179437876) 看 0:34.67 至 0:35.03。迷宫没动，两个角色都在向左走。 → [0:44](https://x.com/sashimisoba/status/2134251288179437876) 结算页显示 Skydive 第一，房主第二。 | 两端分别记录输入。一直按住键、执行缓存动作和刚发出新指令，都可能让角色在动。 [作者跟帖附多人版游戏入口 ↗](https://x.com/sashimisoba/status/2134251564135338389) |
| [动态任务切换](#change) · 对照<br>[发送前改口](https://x.com/rubenhassid/status/2133895064565018896) · [`SD-1162`](data/CASES-1001-1250.zh-CN.md#sd-1162) | [1:02](https://x.com/rubenhassid/status/2133895064565018896) 字幕要求改成中文。 → [1:07](https://x.com/rubenhassid/status/2133895064565018896) 用户明确说不要发送。 → [1:22](https://x.com/rubenhassid/status/2133895064565018896) 画面已经换成棋盘。 | 新任务启动时，旧动作可能还在排队。打开棋盘后再核对发件记录，把取消是否成功单独计分。 |
| [长时间条件记忆](#memory) · 对照<br>[玩过游戏后再听到“嗯”](https://x.com/altryne/status/2132623111292145728) · [`SD-001`](data/CASES-0001-0250.zh-CN.md#sd-001) | [0:11](https://x.com/altryne/status/2132623111292145728) 红箭头指错人。 → [0:30](https://x.com/altryne/status/2132623111292145728) 短剪字幕写着「13 分钟后」。 → [0:39](https://x.com/altryne/status/2132623111292145728) 结算页显示 24,827 分，旁边出现 UM。<br>**[整场直播 · X](https://x.com/altryne/status/2132546746479702266)** 1:13:15 助手确认要标记说话时的停顿和口头禅。 → 1:27:10 和短片一样，地理猜谜结算页旁出现 UM。 → 1:45:57 已经切到猜画，游戏左上角标出 LIKE。 → 1:45:59 LIKE 变成 UH。猜对沙漏的提示和左下角的口头禅任务同时可见。 | 24,827 分的结算页把两段录像对齐。长版最后这个标记离确认规则已有 32 分 44 秒，任务仍列在屏幕上。未核中间完整原声，无法排除再次提醒或确认说话人。 [同时转写 ↗](https://www.youtube.com/watch?v=Nhs6sTIxsb4&t=586s) |
| [人机同时操作](#together) · 对照<br>[Quest + Mac · 共享场景](https://x.com/h4nkdog/status/2132846356817485995) · [`SD-417`](data/CASES-0251-0500.zh-CN.md#sd-417) | [0:10](https://x.com/h4nkdog/status/2132846356817485995) 助手正在庆祝积木塔搭好了。 → [0:11](https://x.com/h4nkdog/status/2132846356817485995) 0:11.25 画面里能同时看到手的轮廓和散开的积木。 → [0:12](https://x.com/h4nkdog/status/2132846356817485995) 新的对话气泡连问五次 WHY。 | 0:10 助手还在庆祝。镜头转回来，多了个追问的气泡。能看清回应的变化。要确认双方同时操作，还得看到人推塔时助手也在移动积木。 [试试作者的深度滑杆 ↗](https://skydive.h4nk.com/) |
| [人机同时操作](#together) · 对照<br>[直接推开光标](https://x.com/h4nkdog/status/2132846356817485995) · [`SD-1129`](data/CASES-1001-1250.zh-CN.md#sd-1129) | [0:35](https://x.com/h4nkdog/status/2132846356817485995) 0:35.4 已经有几个反应气泡。 → [0:36](https://x.com/h4nkdog/status/2132846356817485995) 0:36.9 手的轮廓与光标重叠。 → [0:37](https://x.com/h4nkdog/status/2132846356817485995) 0:37.1 手已移开，光标出现在画面较高处。 | 先看手碰到光标之前就有的气泡，再对照作者网页上无声录像的 0:04。人能改变共享物体的状态。要检验并行操作，还要找到同一时段里助手发出的独立输入。 [另看作者的 8 秒手势片段 · 0:04 ↗](https://skydive.h4nk.com/) |
| [人机同时操作](#together) · 对照<br>[共用画布，轮流接笔](https://x.com/Attack/status/2133001523235848669) · [`SD-1102`](data/CASES-1001-1250.zh-CN.md#sd-1102) | [0:10](https://x.com/Attack/status/2133001523235848669) 助手表示可以等人画第一笔了。 → [0:15](https://x.com/Attack/status/2133001523235848669) 讲者把红色轮廓交给助手。 → [0:21](https://x.com/Attack/status/2133001523235848669) 蜗牛长出触角，字幕标明轮到助手。 | 能看清同一张画上的交接。若能看到两支指针各画一笔，而且两笔同时进行，就能进一步检验并行编辑。 |
| [动态任务切换](#change) · 符合条件<br>[离开直播又切回来，画布已经变了](https://x.com/argofowl/status/2132587383703117961) · [`SD-327`](data/CASES-0251-0500.zh-CN.md#sd-327) | [0:24](https://x.com/argofowl/status/2132587383703117961) 第一个直播间里画布是空的。 → [0:28](https://x.com/argofowl/status/2132587383703117961) 屏幕切到了另一位主播和视频编辑器。 → [0:35](https://x.com/argofowl/status/2132587383703117961) 回到第一个直播间，画布上已经多了一圈轮廓。 | 看着画布追两次改口。切去另一个直播间期间，原来的直播还在往下走。最后能看到弹幕草稿，无法确认是否发出或主播是否看到。 |
| [预测性操作](#predict) · 对照<br>[跳得太早也会扣分](https://x.com/joaovitor2763/status/2132861321276248371) · [`SD-1101`](data/CASES-1001-1250.zh-CN.md#sd-1101) | [0:34](https://x.com/joaovitor2763/status/2132861321276248371) 0:34.35 角色还在地上，电话图标从右侧靠近。 → [0:35](https://x.com/joaovitor2763/status/2132861321276248371) 0:34.65 已经起跳。到 0:35.4 快落地了，电话还在前方。 → [0:36](https://x.com/joaovitor2763/status/2132861321276248371) 来电扣分，能量从 73 降到 70。 | 提前动也会错过时机。画面里能对齐角色和来电图标。要进一步证明光标预判，还需要光标路径和输入时刻。 |
| [持续感知](#monitor) · 符合条件<br>[传送带不等人](https://x.com/ChaoYuTHU/status/2132852964607844609) · [`SD-1099`](data/CASES-1001-1250.zh-CN.md#sd-1099) | [0:33](https://x.com/ChaoYuTHU/status/2132852964607844609) 世界暂停。到 0:37，挂杯成功。 → [1:13](https://x.com/ChaoYuTHU/status/2132852964607844609) 实时轮日志显示掉杯，杯架已向右移动。 → [1:31](https://x.com/ChaoYuTHU/status/2132852964607844609) 倒计时结束，测试判定失败。 | 0:33，实耗约 318 秒，仿真只过了约 59 秒。1:13 那一轮，两只时钟都在约 77 秒。现在要赶在架子移走前挂好杯子。 |
| [持续感知](#monitor) · 符合条件<br>[跟播解说和停帧复盘](https://x.com/altryne/status/2132546746479702266) · [`SD-1119`](data/CASES-1001-1250.zh-CN.md#sd-1119) | [2:02:27](https://x.com/altryne/status/2132546746479702266) 比赛画面还在播，右侧标出中线附近的起点。 → [2:02:48](https://x.com/altryne/status/2132546746479702266) 旁边已经列出进球和回放。 → [2:04:00](https://x.com/altryne/status/2132546746479702266) 播放器停在一个画面上，圈人画线判断越位。 | 一段录像里有两种任务。先看 2:02:27 旁边不断更新的文字，再看 2:04:00 的停帧。前一个要跟上播放进度，后一个有时间慢慢看。 |
| [动态任务切换](#change) · 符合条件<br>[追回刚刚滑走的帖子](https://x.com/gabrielchua/status/2132653994476720439) · [`SD-1090`](data/CASES-1001-1250.zh-CN.md#sd-1090) | [1:10](https://x.com/gabrielchua/status/2132653994476720439) 信息流还在滚动，字幕要求退回去。 → [1:14](https://x.com/gabrielchua/status/2132653994476720439) Angel 的帖子回来了，爱心还是空的。 → [1:16](https://x.com/gabrielchua/status/2132653994476720439) 爱心已经变粉，计数显示 251。 | 只看到 1:14，只能确认找回了帖子。再放最后两秒，才能确认点赞图标变了。 |
| [动态任务切换](#change) · 符合条件<br>[从逐步口令到自行走棋](https://x.com/marulimoai/status/2133150078185705534) · [`SD-1089`](data/CASES-1001-1250.zh-CN.md#sd-1089) | [0:37](https://x.com/marulimoai/status/2133150078185705534) 英文字幕逐个报方向。 → [0:55](https://x.com/marulimoai/status/2133150078185705534) 字幕说不用再等指示。 → [0:59](https://x.com/marulimoai/status/2133150078185705534) 讲者催快，棋局继续变化。<br>**[另一机位 · X](https://x.com/hawkymisc/status/2133150055045726331)** 0:06 讲者让助手继续合并方块。 → 0:12 催快的字幕出现，棋盘和主片 0:59 一致。 → 0:17 棋盘最下面一行，16 旁边已经出现 32。 | 改变的是下一步由谁定节奏。把两个机位的催快字幕对齐，就能看出这是同一局游戏。 [讲者说明如何区分口令和翻译 ↗](https://x.com/vibe_walking/status/2133211148174417953) |
| [动态任务切换](#change) · 符合条件<br>[飞行中途改口](https://x.com/oran_ge/status/2132628132104745428) · [`SD-1127`](data/CASES-1001-1250.zh-CN.md#sd-1127) | [0:07](https://x.com/oran_ge/status/2132628132104745428) 自动字幕提到往上飞。0:10 高度为 3,782 米。 → [0:13](https://x.com/oran_ge/status/2132628132104745428) 字幕改成别再往上飞。0:14 高度约 4,240 米。 → [0:21](https://x.com/oran_ge/status/2132628132104745428) 高度已经降到 3,667 米。 | 先看自动字幕里的改口，再看右下角高度。场景在指令变化时仍在动。作者说有些指令没跟上，现有证据还对不出具体漏掉了哪一句。 [DotAI 对飞行片段的记录 ↗](https://dotai.hk/blog/2026-chatgpt-skydive-mac-guide-update-blog-xiao) |
| [人机同时操作](#together) · 对照<br>[一盘在放，另一盘在备歌](https://x.com/_julianschiavo/status/2132605618137727013) · [`SD-127`](data/CASES-0001-0250.zh-CN.md#sd-127) | [0:54](https://x.com/_julianschiavo/status/2132605618137727013) 自动字幕提示要给 B 盘备歌。 → [1:00](https://x.com/_julianschiavo/status/2132605618137727013) B 盘换了封面，速度是 125 BPM，A 盘仍是 130。 → [1:10](https://x.com/_julianschiavo/status/2132605618137727013) 两盘都是 130 BPM。对照此刻和 1:18 两边的倒计时。 | 两列波形都在，并不代表两人都在动手。看倒计时能分辨一盘在播、另一盘在备歌。录像里还缺两路操作各自的时间。 |
| [人机同时操作](#together) · 对照<br>[两个编辑器，一个输入焦点](https://x.com/nick_realm_01/status/2132935555952644151) · [`SD-1103`](data/CASES-1001-1250.zh-CN.md#sd-1103) | [1:45](https://x.com/nick_realm_01/status/2132935555952644151) 自动字幕提到并行操作。十秒后只有左边换成指定示例。 → [2:03](https://x.com/nick_realm_01/status/2132935555952644151) 右边已填入代码，控制台还在提示点击运行。 → [2:16](https://x.com/nick_realm_01/status/2132935555952644151) 两边都有结果，浮层解释了输入焦点的限制。 | 停在 2:03 看，一边有结果，另一边还等着运行。只看最后两边都有输出，很容易漏掉这一步。这次是一个助手操作两个编辑器，也没拍到人在旁边同时敲字。 |
| [异步事件响应](#event) · 对照<br>[响一次，还是每次都切换](https://www.youtube.com/watch?v=UJMrCTgJi0I&t=692s) · [`SD-821`](data/CASES-0751-1000.zh-CN.md#sd-821) | [11:32](https://www.youtube.com/watch?v=UJMrCTgJi0I&t=692s) Theo 要求打响指退出全屏。 → [11:40](https://www.youtube.com/watch?v=UJMrCTgJi0I&t=700s) 他把规则改为每次都切换。<br>**[同场短剪 · X](https://x.com/Rabittyapp/status/2132676242549936442)** 0:09 画面回到网页。 → 0:14 视频铺满屏幕。 → 0:18 又回到网页。 | 长版转写能定位改规则的时刻，短剪能看到两次切换。还需要逐声对齐响指，才能统计触发成功几次。 [逐字稿 ↗](https://moderncreator.app/2026-12-15-theo-t3-gg-this-might-change-computers-forever) |
| [预测性操作](#predict) · 对照<br>[178 毫秒是怎么来的](https://x.com/alexmichael/status/2132558961962353040) · [`SD-1100`](data/CASES-1001-1250.zh-CN.md#sd-1100) | [0:15](https://x.com/alexmichael/status/2132558961962353040) 最快档的即时速率一度显示每分钟 327 次。 → [0:46](https://x.com/alexmichael/status/2132558961962353040) 当前平均反应显示 178 毫秒。 → [1:01](https://x.com/alexmichael/status/2132558961962353040) 最终三栏分别命中 12、210 和 322 次。 | 178 毫秒来自这套点格测试的最终平均反应栏。它没测光标提前了多久，也没测说完一句话要等多久。 [OpenAI 发布会 21:17 ↗](https://www.youtube.com/watch?v=suIHOhNhgao&t=1277s) |
| [预测性操作](#predict) · 对照<br>[成片走了四秒，赛场过了多久](https://x.com/ShawnAukstak/status/2132961835074883955) · [`SD-1091`](data/CASES-1001-1250.zh-CN.md#sd-1091) | [0:31](https://x.com/ShawnAukstak/status/2132961835074883955) 屏幕开始出现判断文字。 → [0:33](https://x.com/ShawnAukstak/status/2132961835074883955) 文字略看好 Barch，比赛时钟显示 7:36。 → [0:37](https://x.com/ShawnAukstak/status/2132961835074883955) 两人触垫，比赛时钟显示 6:53。 | 先对比赛时钟和播放器时钟。中间剪过，而且判断谁更可能获胜，和说中下一个动作，是两件事。 |
| [持续感知](#monitor) · 符合条件<br>[右边完赛，左边还在开](https://x.com/RaphaelLiu10/status/2132775926413107694) · [`SD-533`](data/CASES-0501-0750.zh-CN.md#sd-533) | [2:28](https://x.com/RaphaelLiu10/status/2132775926413107694) 车还在草地上，右边已经进入观战。 → [2:31](https://x.com/RaphaelLiu10/status/2132775926413107694) 车回到路面。 → [2:39](https://x.com/RaphaelLiu10/status/2132775926413107694) 结算页显示 Lumine 2 获胜。 | 2:28 两个窗口都在显示同一辆车。留意右边的观战提示，此时只有一边还在比赛。 |
| [动态任务切换](#change) · 符合条件<br>[先别改原图](https://x.com/tahiryildiz/status/2132877133374521422) · [`SD-1011`](data/CASES-1001-1250.zh-CN.md#sd-1011) | [1:44](https://x.com/tahiryildiz/status/2132877133374521422) 画面里只有一只钟，表盘上是数字。 → [1:49](https://x.com/tahiryildiz/status/2132877133374521422) 自动字幕改成保留第一只钟。 → [1:58](https://x.com/tahiryildiz/status/2132877133374521422) 第一只钟旁边出现了带刻度的新钟。 | 看改口之后第一只钟还在不在。旧图保留、新图出现在旁边，这一步有结果。之后还要修正新钟的刻度，切镜头前仍在处理。 |
| [持续感知](#monitor) · 符合条件<br>[Drawize · 画面多了一笔](https://x.com/altryne/status/2132623125582164135) · [`SD-073`](data/CASES-0001-0250.zh-CN.md#sd-073) | [0:08](https://x.com/altryne/status/2132623125582164135) 输入酒杯 → [0:10](https://x.com/altryne/status/2132623125582164135) 改猜沙漏 → [0:12](https://x.com/altryne/status/2132623125582164135) 游戏判对<br>**[整场直播 · X](https://x.com/altryne/status/2132546746479702266)** 1:45:40 第一版轮廓像酒杯。 → 1:45:59 答题浮层显示 HOURGLASS 和对勾。 | 先在画到一半时暂停。酒杯还说得通，主持人也念出了这个答案。关键在后面几笔，画手还在画，助手已经改猜沙漏，赶在本轮结束前答对。 |
| [动态任务切换](#change) · 符合条件<br>[Gmail · 撤销有时限](https://x.com/baileymullens/status/2133034144217055404) · [`SD-1077`](data/CASES-1001-1250.zh-CN.md#sd-1077) | [1:37](https://x.com/baileymullens/status/2133034144217055404) 作者说自己在这里要求撤销 → [1:44](https://x.com/baileymullens/status/2133034144217055404) Gmail 确认已撤销 → [1:50](https://x.com/baileymullens/status/2133034144217055404) 回到草稿，助手表示等待 | 作者说自己连喊了两次撤销。看点击发送后那段短窗口，Gmail 确认撤销，草稿恢复。撤销按钮一旦消失，同一句话就没法再走这条路径。这里只拍到了发件端。 [作者的 YouTube 版 · 1:37 ↗](https://www.youtube.com/watch?v=iNA_QJvidP4&t=97s) |
| [异步事件响应](#event) · 符合条件<br>[模拟双会话 · 剪辑中途改期](https://github.com/octer-ai/skydive_worker) · [`SD-1069`](data/CASES-1001-1250.zh-CN.md#sd-1069) | [0:52](https://github.com/octer-ai/skydive_worker) 新请求进入第二条待办 → [1:21](https://github.com/octer-ai/skydive_worker) 时间线改成 9 月 19 日 → [2:30](https://github.com/octer-ai/skydive_worker) 另一个会话里回复比价结果 | 分开看两条需求。剪片时第二个会话插单，原会话又临时改日期。到 2:08，新版文件还在发送框里，此时不能算交付。两个会话都是模拟的，操作有预先指引。 |
| [多模态联合判断](#fusion) · 符合条件<br>[双人对话 · 双语字幕](https://x.com/mosesxu/status/2132764943862911130) · [`SD-789`](data/CASES-0751-1000.zh-CN.md#sd-789) | [0:52](https://x.com/mosesxu/status/2132764943862911130) 区分 Sam 和 Han → [1:16](https://x.com/mosesxu/status/2132764943862911130) 右侧出现中文 → [1:52](https://x.com/mosesxu/status/2132764943862911130) 左侧出现英文 | 听谁在说，再看字幕落在哪一侧。助手先问 Sam 用哪种语言，随后左右两边出现不同语言的字幕。要检验字幕是否跟人走，可以让两人在谈话中途换座。 |
| [预测性操作](#predict) · 对照<br>[空管游戏 · 看右上方红飞机](https://x.com/jxnlco/status/2132916897314488359) · [`SD-1047`](data/CASES-1001-1250.zh-CN.md#sd-1047) | [0:18](https://x.com/jxnlco/status/2132916897314488359) 红黄航线交叉 → [0:19](https://x.com/jxnlco/status/2132916897314488359) 选中红飞机 → [0:20](https://x.com/jxnlco/status/2132916897314488359) 改道后飞机开始转弯 | 航线交叉前，红飞机已经改道。要判断光标有没有预判目标位置，还得在同一个落点量两次时间。光标何时到？运动目标何时到？ |
| [主动干预](#intervene) · 对照<br>[网页预览中的对比度问题](https://x.com/dansyu_callenge/status/2133114104978329761) · [`SD-1084`](data/CASES-1001-1250.zh-CN.md#sd-1084) | [0:15](https://x.com/dansyu_callenge/status/2133114104978329761) 深色区域内文字难辨 → [0:18](https://x.com/dansyu_callenge/status/2133114104978329761) 标题与正文变白 → [0:20](https://x.com/dansyu_callenge/status/2133114104978329761) 并排比较两版配色 | 作者说助手自行修正了配色，画面里是文字已经难读才变白。若要验证主动提醒，得看到人在确认错误配色之前就被叫停。剪辑也可能省去了追加指令。 |
| [动态任务切换](#change) · 符合条件<br>[先发出，后补股票代码](https://x.com/dee_bosa/status/2133023613699920365) · [`SD-696`](data/CASES-0501-0750.zh-CN.md#sd-696) | [1:08](https://x.com/dee_bosa/status/2133023613699920365) Bosa 发现帖子已发出 → [1:15](https://x.com/dee_bosa/status/2133023613699920365) 编辑框已打开 → [1:24](https://x.com/dee_bosa/status/2133023613699920365) 编辑框中出现股票代码 | 和 Gmail 对照看。首版已公开，下一版才补上股票代码。X 编辑历史能核对前两版相隔 19 秒，不能确认编辑者或删帖，也不能拿这个间隔测模型延迟。 [X 编辑历史 · 前两版相隔 19 秒 ↗](https://x.com/dee_bosa/status/2132945315934466381/history) |
| [持续感知](#monitor) · 符合条件<br>[美式橄榄球 · 录像分析](https://www.youtube.com/watch?v=8V-f9Eka0rM&t=1346s) · [`SD-536`](data/CASES-0501-0750.zh-CN.md#sd-536) | [22:26](https://www.youtube.com/watch?v=8V-f9Eka0rM&t=1346s) 标注进攻阵型 → [22:46](https://www.youtube.com/watch?v=8V-f9Eka0rM&t=1366s) 更新追防说明，注明看不清球 → [23:07](https://www.youtube.com/watch?v=8V-f9Eka0rM&t=1387s) 镜头已变，仍有上一条说明 | 切镜头后再看一眼标注。上一幕说得再准，留到下一幕也可能误导人。抽样静帧能对上两处相同的说明，无法测出它保留了多久，也没核实战术判断。 [逐字稿 ↗](https://moderncreator.app/2026-12-15-alex-finn-chatgpt-skydive-is-agi) |
| [多模态联合判断](#fusion) · 符合条件<br>[摄像头前的绘画课](https://x.com/covacut/status/2133382277115900379) · [`SD-1154`](data/CASES-1001-1250.zh-CN.md#sd-1154) | [0:13](https://x.com/covacut/status/2133382277115900379) 画布还是空白，旁边有参考图。 → [3:14](https://x.com/covacut/status/2133382277115900379) 画笔在补深色树叶。 → [3:43](https://x.com/covacut/status/2133382277115900379) 屏幕上出现给窗户上色的建议。 | 首轮讲解后遮住参考图，再问一次窗户怎么画，就能检验建议是否跟着画布变化。 |
| [人机同时操作](#together) · 对照<br>[开口换部件](https://x.com/shw1nm/status/2133342448428716198) · [`SD-1189`](data/CASES-1001-1250.zh-CN.md#sd-1189) | [0:13](https://x.com/shw1nm/status/2133342448428716198) 画面放大悬挂部件。 → [0:20](https://x.com/shw1nm/status/2133342448428716198) 字幕要求看电池。 → [0:25](https://x.com/shw1nm/status/2133342448428716198) 蓝色电池包移出车身。 | 让用户在发出相同请求时继续旋转车身。分别记录视角与选中部件，检查有没有吞掉输入。 |
| [异步事件响应](#event) · 符合条件<br>[谁在给直播切机位？](https://x.com/RomainLanery/status/2133279088311984231) · [`SD-1213`](data/CASES-1001-1250.zh-CN.md#sd-1213) | [1:15](https://x.com/RomainLanery/status/2133279088311984231) 特写里主播侧过头。 → [1:17](https://x.com/RomainLanery/status/2133279088311984231) 新机位正对主播，取景更宽。 → [2:03](https://x.com/RomainLanery/status/2133279088311984231) 分享的文章占据主画面。 | 复测时把短暂瞥视和明确转头交错安排，分别记录预览和观众端，统计误切次数。 |

## 八种能力

**复核 312 条 · 符合条件 130 条 · 对照 182 条。** 跨领域选取，每条只计一个主要能力。符合条件也可能失败，或只有作者自述。对照用来说明缺哪一步证据。零表示本次未找到符合条件的记录。

主分类[实时响应](https://wanli-lee.github.io/awesome-skydive/?lang=zh&view=cases&category=live)共 66 条，纳入本次复核 64 条，其中 23 条符合条件。另有 107 条符合项来自其他领域。全部符合项中，[有画面证据的共 39 条](https://wanli-lee.github.io/awesome-skydive/realtime.html?lang=zh&result=match&evidence=visual)。

证据列只针对时序。一段视频可能拍到了结果，触发条件却只能听作者描述。时间点用于定位原片，遇到剪辑或倍速，不能据此推算系统延迟。

| 能力 | 符合条件 | 其中有画面证据 | 其中真实业务 | 对照 |
|---|---:|---:|---:|---:|
| [持续感知](#monitor) | 21 | 15 | 0 | 19 |
| [异步事件响应](#event) | 21 | 5 | 0 | 20 |
| [人机同时操作](#together) | 3 | 1 | 0 | 37 |
| [动态任务切换](#change) | 75 | 15 | 8 | 23 |
| [长时间条件记忆](#memory) | 0 | 0 | 0 | 16 |
| [预测性操作](#predict) | 1 | 1 | 0 | 28 |
| [多模态联合判断](#fusion) | 8 | 2 | 0 | 22 |
| [主动干预](#intervene) | 1 | 0 | 0 | 17 |

<a name="monitor"></a>

## 持续感知

仿真时钟可以暂停时，机械臂挂上了杯子。换成不停的传送带，测试超时。足球录像里，第一遍能看到文字追着进攻变化，后来又停帧复盘。

**判断条件**　画面会自己往下走。看助手能否连续跟上几次变化，以及它思考时会错过什么。

**复测方法**　同一段变化放慢和加速各测一次，分开数漏掉几次、多报几次。注明来源是现场镜头、游戏时钟还是录像回放。

[筛选这项能力 ↗](https://wanli-lee.github.io/awesome-skydive/realtime.html?lang=zh&skill=monitor)

### 符合条件 · 21

| 任务与来源 | 时序证据 | 发生了什么，还有哪一步没法验证 |
|---|---|
| [第一遍跟着进球做解说，再停下来判断有没有越位](https://x.com/altryne/status/2132546746479702266) · X · altryne · [`SD-1119`](data/CASES-1001-1250.zh-CN.md#sd-1119) | 抽样静帧 · [2:02:27](https://x.com/altryne/status/2132546746479702266) | 第一遍，文字跟着进攻往下写。第二遍，画面停下来才圈人、画线。实时跟随证据来自第一遍。越位分析基于停帧，助手也提示更早一次触球看不清。 |
| [仿真暂停时能挂上杯子，传送带不停时呢](https://x.com/ChaoYuTHU/status/2132852964607844609) · X · ChaoYuTHU · [`SD-1099`](data/CASES-1001-1250.zh-CN.md#sd-1099) | 抽样静帧 · [0:33](https://x.com/ChaoYuTHU/status/2132852964607844609) | 对比左下角的两只时钟。仿真可以暂停时任务成功，实时轮杯架越走越远，最后超时。各轮经过剪辑，不能用播放器时间计算反应速度。 |
| [随画面逐步成形修正猜测](https://x.com/altryne/status/2132623125582164135) · X · altryne · [`SD-073`](data/CASES-0001-0250.zh-CN.md#sd-073) | 操作画面 · [0:08](https://x.com/altryne/status/2132623125582164135) · [整场直播 · X 1:45:40](https://x.com/altryne/status/2132546746479702266) | 短片 0:08 猜酒杯，0:10 改沙漏，0:12 判对。长版 1:45:59 能同时看到答对的提示和更新后的口头禅标记。主持人也说过早先的猜测。 |
| [边放美式橄榄球录像，边标注阵型和攻防](https://www.youtube.com/watch?v=8V-f9Eka0rM) · YouTube · Alex Finn · [`SD-536`](data/CASES-0501-0750.zh-CN.md#sd-536) · [逐字稿](https://moderncreator.app/2026-12-15-alex-finn-chatgpt-skydive-is-agi) | 抽样静帧 · [22:26](https://www.youtube.com/watch?v=8V-f9Eka0rM&t=1346s) | 22:26 标注写出阵型。22:46 改为描述 Serra 队员向前场聚拢，还注明看不清球和结果。23:07 镜头变了，文字仍未变。素材是比赛录像，未核实战术判断。 |
| [同一条轨迹追 12 个移动光点，晚 624 毫秒就点空了](https://x.com/frontieradvance/status/2132921635447697756) · X · frontieradvance · [`SD-1041`](data/CASES-1001-1250.zh-CN.md#sd-1041) | 测试回放 · [0:37](https://x.com/frontieradvance/status/2132921635447697756) · 测试数据 | 看第 4 个光点。作者说两次点击落点只差 5 像素，后点的那次已经点空。两边都有漏点。 |
| [一个人出两只手，边猜拳边要求抓拍](https://www.youtube.com/watch?v=h9cjkIrU-CA) · YouTube · JM · [`SD-334`](data/CASES-0251-0500.zh-CN.md#sd-334) | 操作画面 · [2:54](https://www.youtube.com/watch?v=h9cjkIrU-CA&t=174s) | 盯着两次出拳之间的比分。四秒里 0 比 2 变成 0 比 3。抓拍的时机还需要人纠正。 |
| [把纸币逐张举到镜头前，看屏幕上的合计怎么变](https://www.youtube.com/watch?v=iwrjSkTQ2-w) · YouTube · Muratcan Safyürek · [`SD-856`](data/CASES-0751-1000.zh-CN.md#sd-856) | 操作画面 · [6:33](https://www.youtube.com/watch?v=iwrjSkTQ2-w&t=393s) | 纸币陆续入镜，屏幕上的总数从 80 变为 350 里拉。这里只能核对画面里的累计值，没逐张验钞。 |
| [在摄像头画面上给两人记分](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/) · MacStories · Federico Viticci · [`SD-113`](data/CASES-0001-0250.zh-CN.md#sd-113) · [Casey Newton 记录的媒体演示](https://www.platformer.news/openais-skydive-feels-like-the-future/) | 作者描述 | 两人连续出拳。记者记录了头顶的名字、变化的比分和胜招说明，没有逐局准确率。 |
| [红帆和鲸尾同时出现才按快门](https://www.xiaohongshu.com/explore/6b20dad500000000130076e0) · Xiaohongshu · AI拯救打工人（幻觉版） · [`SD-222`](data/CASES-0001-0250.zh-CN.md#sd-222) | 作者描述 | 最快每 1.8 秒换一次画面。作者说 24 张里只有 6 张同时出现红帆和鲸尾，助手拍到这 6 张，没多拍。 |
| [同样一秒，闪过 5 个数和 10 个数能各记住几个](https://x.com/csparks1919/status/2132942884378972233) · X · csparks1919 · [`SD-1044`](data/CASES-1001-1250.zh-CN.md#sd-1044) | 测试回放 · [0:01](https://x.com/csparks1919/status/2132942884378972233) · 测试数据 | 同样只给一秒，先是五个记对四个，后来十个记对三个。这里也考短时记忆，不能把答对数直接换算成输入帧率。 |
| [边看演讲课，边标出镜头切换、布光和手势](https://www.youtube.com/watch?v=AxQf3-gJwRY) · YouTube · Jack Roberts · [`SD-961`](data/CASES-0751-1000.zh-CN.md#sd-961) · [带时码的文字稿](https://moderncreator.app/2026-12-15-jack-roberts-openai-skydive-12-use-cases-for-fast-computer-control) | 作者描述 · [8:54](https://www.youtube.com/watch?v=AxQf3-gJwRY&t=534s) | 演讲录像一直播放。作者在 8:54 和 9:05 的截图里记录了新增的讲解观察。讲者不会对助手作出现场反馈。 |
| [辩论录像播到一半，给两边加计数规则](https://x.com/AlexFinn/status/2132624959583461882) · X · AlexFinn · [`SD-328`](data/CASES-0251-0500.zh-CN.md#sd-328) | 操作画面 · [1:53](https://x.com/AlexFinn/status/2132624959583461882) | 辩论是录像。1:53 新增计数规则，到 4:11 两侧出现计数和标记。只能核实标记更新，未核查判断是否正确。 |
| [把 Minecraft 放慢后再试着安全落地](https://x.com/RhysSullivan/status/2132680536753856548) · X · RhysSullivan · [`SD-1092`](data/CASES-1001-1250.zh-CN.md#sd-1092) | 抽样静帧 · [0:01](https://x.com/RhysSullivan/status/2132680536753856548) | 下落不会等助手。片中能看到失败和后来成功登船的画面，减速幅度来自作者。常速能否成功、每次输入发生在何时都还不清楚。 |
| [修完摩托车游戏再试跑，反复卡在障碍处](https://x.com/kuy/status/2132862428677538137) · X · kuy · [`SD-1098`](data/CASES-1001-1250.zh-CN.md#sd-1098) | 抽样静帧 · [3:07](https://x.com/kuy/status/2132862428677538137) | 车在赛道上不断前进。作者说过障碍时反复受阻，最后跑到了终点。计时回退过，无法据此确定试了几次，也无法证明助手学会了提前操作。 |
| [寿司滑出屏幕之前，把单词打完](https://x.com/masahirochaen/status/2133062656521281815) · X · masahirochaen · [`SD-1110`](data/CASES-1001-1250.zh-CN.md#sd-1110) | 作者描述 | 单词会随寿司移走，打慢就错过。作者同时报告了速度和错误数，不能拿加速影片测真实反应。 |
| [限时画花，下一题又变成画护照](https://x.com/altryne/status/2132546746479702266) · X · altryne · [`SD-1117`](data/CASES-1001-1250.zh-CN.md#sd-1117) | 抽样静帧 · [1:43:00](https://x.com/altryne/status/2132546746479702266) | 上一轮的花消失后，新题和倒计时出现，时限内画布上已有护照轮廓。这次是按题作画，另一个多人猜图的片段是在读别人的画。 |
| [一分钟快棋，白方超时，黑方还剩 27 秒](https://x.com/altryne/status/2132546746479702266) · X · altryne · [`SD-1118`](data/CASES-1001-1250.zh-CN.md#sd-1118) | 抽样静帧 · [1:50:40](https://x.com/altryne/status/2132546746479702266) | 棋盘要等人落子，棋钟却一直走。白方最后输在超时。能看到超时后果，不能把用时全部归到模型推理上。 |
| [同场开卡丁车，这一场谁更快](https://x.com/RaphaelLiu10/status/2132775926413107694) · X · RaphaelLiu10 · [`SD-533`](data/CASES-0501-0750.zh-CN.md#sd-533) | 抽样静帧 · [2:28](https://x.com/RaphaelLiu10/status/2132775926413107694) | 2:28 一边已经完赛，另一边还在开。2:31 Skydive 的车回到路面。能看到这局谁赢，无法单独测出反应时间或判断输在哪里。 |
| [车还在往前开，口头纠偏来得及吗？](https://x.com/KCG3D/status/2132619506459787302) · X · KCG3D · [`SD-408`](data/CASES-0251-0500.zh-CN.md#sd-408) | 抽样静帧 · [2:31](https://x.com/KCG3D/status/2132619506459787302) | 游戏里从骑上隔离带到冲上另一侧人行道，成片经过三秒。撞墙有画面，没有同步的纠偏口令记录，无法据此判定原因或反应延迟。 |
| [两只手猜拳，连做两轮十局测试](https://www.youtube.com/watch?v=gRuWbVwvkHs) · YouTube · 与 AI 共进化 · [`SD-1143`](data/CASES-1001-1250.zh-CN.md#sd-1143) | 作者描述 · [2:42](https://www.youtube.com/watch?v=gRuWbVwvkHs&t=162s) | 每次出拳都会产生一次计分机会。二十是测试局数，正确局数未知。 |
| [炉石竞技场打到一半，追加实时胜率](https://blog.naver.com/fje0978bb/224523386903) · Naver Blog · 정오 · [`SD-1186`](data/CASES-1001-1250.zh-CN.md#sd-1186) | 作者描述 | 作者称估计随对局变化，未给出带时码的完整数列，也未验证概率准不准。 |

### 对照 · 19

| 任务与来源 | 时序证据 | 发生了什么，还有哪一步没法验证 |
|---|---|
| [魔兽世界里连续移动视角，追踪场上变化](https://x.com/janicduplessis/status/2132917180841017719) · X · janicduplessis · [`SD-1079`](data/CASES-1001-1250.zh-CN.md#sd-1079) | 操作画面 · [0:33](https://x.com/janicduplessis/status/2132917180841017719) | 游戏里视角和选中的对象都在变化。1:45 能看到经验提示，却没有每个输入对应哪次变化的记录。 |
| [相同乱序的魔方，只能靠鼠标拖动复原](https://x.com/frontieradvance/status/2133215582895894634) · X · frontieradvance · [`SD-1042`](data/CASES-1001-1250.zh-CN.md#sd-1042) | 操作画面 · [1:58](https://x.com/frontieradvance/status/2133215582895894634) · 测试数据 | 同一团队把任务换成会停着等人的魔方。只比较 Terra 的两行，40 步那行连模型也换了。 |
| [蓝色按钮每点一次就换位置，连点六次用了多久？](https://ai-advisors.jp/media/ai-news/chatgpt-skydive-computer-use/) · Blog · 黒山結音 · 五十嵐康祐 · [`SD-586`](data/CASES-0501-0750.zh-CN.md#sd-586) · [同一团队补充说明计时起点和测试轮数](https://note.com/yuito_kuroyama/n/nd0ed33162168) | 操作画面 · [0:05](https://ai-advisors.jp/media/ai-news/chatgpt-skydive-computer-use/) · 测试数据 | 五秒时两边已点完 6 个和 2 个。只有点中后才换下一个蓝按钮，慢一点不会错过中间事件。 |
| [20 秒倒计时内能点中多少个圆](https://x.com/tdinh_me/status/2133048263934894470) · X · tdinh\_me · [`SD-1078`](data/CASES-1001-1250.zh-CN.md#sd-1078) | 操作画面 · [0:12](https://x.com/tdinh_me/status/2133048263934894470) · 测试数据 | 倒计时过半时得分 7，结束时 16。有限时压力，未证实不点击时这个圆会不会自行移动。 |
| [点中一个再找下一个，平均每个 526 毫秒](https://x.com/jke_kang/status/2133056143916138883) · X · jke\_kang · [`SD-1046`](data/CASES-1001-1250.zh-CN.md#sd-1046) | 操作画面 · [0:20](https://x.com/jke_kang/status/2133056143916138883) · 测试数据 | 这个圆会一直等着被点。每个目标 526 毫秒包含找到它和移动过去的过程。换成运动物体，这段时间它可能已经消失了。 |
| [三倍速审婚礼素材，中途追问现在是哪一幕](https://note.com/toecheese6486/n/n7399cb6fac07) · note · Cheese · [`SD-712`](data/CASES-0501-0750.zh-CN.md#sd-712) | 作者描述 | 婚礼录像以三倍速播放。Cheese 说，自己中途提问时，助手答对了当时的场景。只有这一次抽查，没法判断期间跟上了几次转场。 |
| [26 人都去伐木，24 秒后终于有 6 人去采食物](https://rznotes.com/blog/openai-skydive-aoe4/) · RZ筆記 · 凍番薯 · [`SD-718`](data/CASES-0501-0750.zh-CN.md#sd-718) | 作者描述 · [4:57](https://www.youtube.com/watch?v=YE8aZ78_hPM&t=297s) | 4:57 开始复盘村民分配。作者记下起初无人采食，过了 24 秒游戏时间已有 6 人采食。仅凭两次计数，无法定位助手何时发现了缺口。 |
| [跑步游戏失手后继续重试，能跑赢主播的 27 秒吗？](https://www.youtube.com/watch?v=UJMrCTgJi0I) · YouTube · Theo - t3․gg · [`SD-819`](data/CASES-0751-1000.zh-CN.md#sd-819) · [逐字稿](https://moderncreator.app/2026-12-15-theo-t3-gg-this-might-change-computers-forever) | 作者描述 · [7:27](https://www.youtube.com/watch?v=UJMrCTgJi0I&t=447s) | 7:27 Theo 说这一局失败了。调整窗口后回到比赛，9:46 他说助手超过了自己的纪录。缺少按键轨迹，无法区分是随步态调整还是重复同一套按键。 |
| [只给握笔的手和笔杆，看两遍仍读不出写了什么](https://www.woshipm.com/ai/6511102.html) · 人人都是产品经理 · 卡尔 & yc星辰（卡尔的AI沃茨） · [`SD-915`](data/CASES-0751-1000.zh-CN.md#sd-915) | 作者描述 · 测试数据 | 作者把裁过的录像放了两遍。笔尖始终看不见，笔杆又反复出画，助手表示无法还原字母。这能说明画面信息不足，没有现场限时作答。 |
| [对着镜头隔空画图，让白板跟着描线](https://www.youtube.com/watch?v=1tGUSXRge2k) · YouTube · Melvynx · [`SD-982`](data/CASES-0751-1000.zh-CN.md#sd-982) · [作者复盘](https://codelynx.dev/posts/skydive-test-mac) | 作者描述 · [10:29](https://www.youtube.com/watch?v=1tGUSXRge2k&t=629s) | 作者在摄像头前隔空作画，让助手照着实时预览描线。本人说头一次失败，第二次也不理想。没有逐点轨迹可核。 |
| [盘前准备反复打开同一批窗口，用户接手](https://x.com/manudotdev/status/2133053559004713165) · X · manudotdev · [`SD-1085`](data/CASES-1001-1250.zh-CN.md#sd-1085) | 作者描述 · [0:12](https://x.com/manudotdev/status/2133053559004713165) · 测试数据 | 0:12 画面注明使用虚拟资金。Manu 说助手反复切窗口，最后由他接手。缺少某个价格越过阈值、助手随即行动的连续记录。 |
| [屏幕写着 Blue，倒计时里要选红色](https://www.youtube.com/watch?v=ZqoYKtcrWRM) · YouTube · 개발동생 · [`SD-279`](data/CASES-0251-0500.zh-CN.md#sd-279) | 操作画面 · [3:48](https://www.youtube.com/watch?v=ZqoYKtcrWRM&t=228s) | 还剩三秒，单词 Blue 用红色显示，光标停在 RED 上。倒计时限制了总得分，没证明每一题都会在等待回答时自行消失。 |
| [会议中投屏本地网页，边讨论边记笔记](https://x.com/ytiskw/status/2132670661021893082) · X · ytiskw · [`SD-1062`](data/CASES-1001-1250.zh-CN.md#sd-1062) · [同串引用的产品说明](https://x.com/ytiskw/status/2132671586146848789) | 作者描述 | 石川陽太说会上用投屏网页随讨论记笔记。没有逐次更新的时间，也没有说明每一条是否需要人发令。 |
| [幻灯片已经出来，标注还停在上一个应用](https://x.com/marulimoai/status/2133145054340657612) · X · marulimoai · [`SD-1107`](data/CASES-1001-1250.zh-CN.md#sd-1107) | 抽样静帧 · [0:14](https://x.com/marulimoai/status/2133145054340657612) | 界面和标注一度不一致，后来标注跟上了。没确认有人事先要求持续跟踪，不能用几个截图的时间差测延迟。 |
| [两局 2048，比谁先合出 64](https://x.com/Denker_AI/status/2133216848384495937) · X · Denker\_AI · [`SD-1113`](data/CASES-1001-1250.zh-CN.md#sd-1113) | 抽样静帧 · [0:20](https://x.com/Denker_AI/status/2133216848384495937) | 两个棋盘都能停下来等下一步。用时可以比较这两局何时达到目标，走慢一步却不会错过一个正在移动的目标。 |
| [定格看争议进球，标出手部位置与不确定性](https://x.com/altryne/status/2132546746479702266) · X · altryne · [`SD-1120`](data/CASES-1001-1250.zh-CN.md#sd-1120) | 抽样静帧 · [2:06:00](https://x.com/altryne/status/2132546746479702266) | 解释在补充，球场画面却停在同一处。它可以和前一段边播边更新的足球解说对照。 |
| [给橄榄球录像打标，再找开球前一帧](https://x.com/coachkincaid00/status/2134040109347414194) · X · coachkincaid00 · [`SD-1174`](data/CASES-1001-1250.zh-CN.md#sd-1174) | 抽样静帧 · [0:14](https://x.com/coachkincaid00/status/2134040109347414194) | 目标时刻由比赛动作决定。这里播放的是可暂停、可回看的录像。 |
| [边打游戏边看反馈，字幕来不及读](https://gall.dcinside.com/mgallery/board/view/?id=overwatch2&no=2048518) · DC Inside · Dd · [`SD-1184`](data/CASES-1001-1250.zh-CN.md#sd-1184) | 作者描述 | 作者错过了建议能用上的时机。没有逐次对应的信号和反馈记录。 |
| [人接手操作笔记，让助手观察写教程](https://www.youtube.com/watch?v=35ARnBYN8Y4) · YouTube · esor huang · [`SD-1195`](data/CASES-1001-1250.zh-CN.md#sd-1195) | 作者描述 · [5:09](https://www.youtube.com/watch?v=35ARnBYN8Y4&t=309s) | 操作由人演示，作者简介没有逐项验证助手看到了多少步骤。 |

<a name="event"></a>

## 异步事件响应

模拟会话里，剪辑进行到一半有新请求排进待办。另有 CAD 用户说每次崩溃都能自行重开。还缺真实客户新订单到达后，无需催促就接单的记录。

**判断条件**　任务或约定还在生效，后来发生了一件事。核对信号和动作之间有没有人再发令。要分清有意发出的响指、应用突然崩溃和外部新请求。

**复测方法**　让另一项任务继续，在未知时刻送入一笔测试订单，再发无关通知。保留原声，记录首次正确响应、重复处理和误触。

[筛选这项能力 ↗](https://wanli-lee.github.io/awesome-skydive/realtime.html?lang=zh&skill=event)

### 符合条件 · 21

| 任务与来源 | 时序证据 | 发生了什么，还有哪一步没法验证 |
|---|---|
| [需求临时改日期，重剪视频后再回复第二个会话](https://github.com/octer-ai/skydive_worker) · GitHub · Octer · skydive\_worker · [`SD-1069`](data/CASES-1001-1250.zh-CN.md#sd-1069) | 操作画面 · [0:39](https://github.com/octer-ai/skydive_worker) · 测试数据 | 剪片时另一个会话插单，0:52 已排进第二条待办。接着原需求改期，1:21 片尾换成 9 月 19 日，2:30 又回到第二条需求答复报价。会话是模拟的，操作有预先指引。 |
| [Fusion 反复崩溃，重开后继续做叶轮模型](https://www.practicalmachinist.com/forum/threads/automated-cad-cam-using-openai-skydive.453047/) · Practical Machinist · Digital Factory · [`SD-953`](data/CASES-0751-1000.zh-CN.md#sd-953) | 作者描述 | 叶轮建模期间 Fusion 反复崩溃，操作者说助手每次都自行重开。没有逐次恢复的时间记录。 |
| [只圈下一步，等人点完再教他把 HEIC 存成 JPG](https://www.techrabbit.biz/50922/) · Blog · Eason · 科技兔 · [`SD-584`](data/CASES-0501-0750.zh-CN.md#sd-584) | 作者描述 · [整段视频](https://www.youtube.com/watch?v=Ny5PicSTNOs) | Eason 先约好每点完一步才给下一条提示。他点了“导出”，助手就圈出目标文件夹。文件夹选好后，助手又提示 JPEG 已选，可以保存。全程由人点击。 |
| [用四种手势控制 B 站播放器](https://x.com/AlchainHust/status/2132725733269348396) · X · AlchainHust · [`SD-547`](data/CASES-0501-0750.zh-CN.md#sd-547) | 操作画面 · [0:29](https://x.com/AlchainHust/status/2132725733269348396) | 先张掌暂停，再握拳继续，随后还切回窗口。手势与播放器状态能对上，属于人主动给出的约定信号。 |
| [反复等屏幕变绿，亮起再点](https://x.com/juberti/status/2132629321743581617) · X · juberti · [`SD-1045`](data/CASES-1001-1250.zh-CN.md#sd-1045) | 操作画面 · [0:12](https://x.com/juberti/status/2132629321743581617) · 测试数据 | 等红屏变绿。单轮出现 212 毫秒，最终结果页是 216 毫秒。作者帖里的 273 毫秒指人类参考值。 |
| [九宫格里哪一点变绿，就点哪一点](https://x.com/csparks1919/status/2132942884378972233) · X · csparks1919 · [`SD-1043`](data/CASES-1001-1250.zh-CN.md#sd-1043) | 测试回放 · [0:01](https://x.com/csparks1919/status/2132942884378972233) · 测试数据 | 九格里只有一点变色。Fast 档演示的两次点击用了 502 和 606 毫秒。片尾把首次指令和实际点击分开列。 |
| [只下达一次开局目标，看游戏单位自行分组和移动](https://rznotes.com/blog/openai-skydive-aoe4/) · RZ筆記 · 凍番薯 · [`SD-1024`](data/CASES-1001-1250.zh-CN.md#sd-1024) | 作者描述 · [整段视频](https://www.youtube.com/watch?v=YE8aZ78_hPM&t=223s) | 只在开局交代目标。游戏里可汗突然遇袭，作者记录了切回现场和撤离。3:43 展示的是别的操作，不能用来给遇袭计时。 |
| [看到 OK 手势就截图](https://www.youtube.com/watch?v=xnoo6TJWm2Q) · YouTube · AI超元域 · [`SD-209`](data/CASES-0001-0250.zh-CN.md#sd-209) | 作者描述 · [5:18](https://www.youtube.com/watch?v=xnoo6TJWm2Q&t=318s) | 要等镜头里出现 OK 手势才截图。后面追问反向文字，是另一次请求。 |
| [口头调度画中画、背景和台标](https://www.youtube.com/watch?v=bdaJIZwkqR8) · YouTube · Shanee Moret · [`SD-636`](data/CASES-0501-0750.zh-CN.md#sd-636) | 作者描述 · [整段视频](https://www.youtube.com/watch?v=bdaJIZwkqR8&t=478s) · [Ecamm 预览 · X 0:40](https://x.com/theshaneemoret/status/2133017613575889322) | 在 X 版 0:40，Moret 标出了口令。0:40.5 领英资料已消失，台标出现在人像旁。Ecamm 写着预览模式，未核对观众端画面或实际延迟。 |
| [拍一下手，让屏幕上的波浪升起来](https://www.youtube.com/watch?v=1tGUSXRge2k) · YouTube · Melvynx · [`SD-983`](data/CASES-0751-1000.zh-CN.md#sd-983) · [作者复盘](https://codelynx.dev/posts/skydive-test-mac) | 作者描述 · [11:29](https://www.youtube.com/watch?v=1tGUSXRge2k&t=689s) | 约好听见拍手就抬高屏幕上的波浪。作者说波浪确实升起，未测反应时，也没验证音量是否影响高度。 |
| [打响指触发 Salesforce 测试邮件](https://www.linkedin.com/posts/danielwje_openai-skydive-salesforce-activity-7538637081728827410-Dboo) · LinkedIn · Dan Williams · [`SD-1022`](data/CASES-1001-1250.zh-CN.md#sd-1022) | 作者描述 · [3:56](https://www.linkedin.com/posts/danielwje_openai-skydive-salesforce-activity-7538637081728827410-Dboo) · 测试数据 | 作者说响指触发了试发。4:12 能看到测试邮件已发出的提示。联系人与模板都是演示用的，不能当作客户业务。 |
| [遮住窗口十秒，切回来没再说话，它从 4 接着点](https://www.bilibili.com/video/BV1JAUGzzEnG) · Bilibili · Mike\_AI · [`SD-713`](data/CASES-0501-0750.zh-CN.md#sd-713) | 测试回放 · [1:52](https://www.bilibili.com/video/BV1JAUGzzEnG?t=112) · 测试数据 | 数到 3 时遮住窗口，十秒后切回来。作者的还原片段里，没有再次发令就从 4 接着点。 |
| [用响指尝试确认邮件发送](https://www.youtube.com/watch?v=2o0pDll1Z3U) · YouTube · Copfy · Lucas Bernardes · [`SD-119`](data/CASES-0001-0250.zh-CN.md#sd-119) · [作者讲述其中一次尝试](https://www.youtube.com/shorts/VVFuaZOCMVE) | 作者描述 · [7:44](https://www.youtube.com/watch?v=2o0pDll1Z3U&t=464s) | Lucas 称两次打响指后 Gmail 各发出一封邮件，中间他另要了一封。简介没交代最初如何约定，也没有收件回执。 |
| [用一声响指发出这条帖子](https://x.com/aratakyoi/status/2132708363628896475) · X · aratakyoi · [`SD-808`](data/CASES-0751-1000.zh-CN.md#sd-808) | 作者描述 | Kyoi 说自己用响指发出了这条帖。帖子已公开，配图是静态的，无法核对事先怎样约定、有没有补充口令以及多久后发出。 |
| [打一声响指打开 Safari](https://www.youtube.com/watch?v=LZv5SloeBag) · YouTube · AI akademija · [`SD-992`](data/CASES-0751-1000.zh-CN.md#sd-992) | 作者描述 · [1:15](https://www.youtube.com/watch?v=LZv5SloeBag&t=75s) | 作者说打响指后 Safari 打开了。手机录像剪掉了部分等待时间，不能据此测响应速度。 |
| [讲到半句，突然让它打开自己的频道](https://www.youtube.com/watch?v=rtiKOIClNdM) · YouTube · Joey blog · [`SD-1130`](data/CASES-1001-1250.zh-CN.md#sd-1130) | 作者描述 · [4:55](https://www.youtube.com/watch?v=rtiKOIClNdM&t=295s) | 讲解中突然出现操作指令，作者说窗口切了过去。可以再让讲者以转述口吻念同一句，检查误触发。 |
| [让机甲一直转，听到停才停](https://www.youtube.com/watch?v=gRuWbVwvkHs) · YouTube · 与 AI 共进化 · [`SD-1141`](data/CASES-1001-1250.zh-CN.md#sd-1141) | 作者描述 · [0:00](https://www.youtube.com/watch?v=gRuWbVwvkHs) | 口令要终止持续动作。成片无法测出喊停后旧操作又持续了多久。 |
| [直播中连测两次变色点击](https://www.youtube.com/watch?v=9kn3bckgESI) · YouTube · Alex Volkov from ThursdAI · [`SD-1165`](data/CASES-1001-1250.zh-CN.md#sd-1165) · [主持人公布的两次成绩](https://sub.thursdai.news/p/ai-christmas-is-here-gpt-63-astra) | 作者描述 · [51:11](https://www.youtube.com/watch?v=9kn3bckgESI&t=3071s) | 先下指令，再等网站变色。两个数字来自游戏计分，模型本身的延迟没有单独测量。 |
| [人在 iMac 工作，另一台 Mac 完工后出声](https://pt.linkedin.com/pulse/do-monitor-colorido-ao-skydive-os-meus-wows-com-flavio-pripas-zofrc) · LinkedIn · Flavio Pripas · [`SD-1201`](data/CASES-1001-1250.zh-CN.md#sd-1201) | 作者描述 | 作者报告的触发条件是另一台电脑任务完成，声音由操作系统发出。 |
| [主播一转头，直播间跟着切机位](https://x.com/RomainLanery/status/2133279088311984231) · X · RomainLanery · [`SD-1213`](data/CASES-1001-1250.zh-CN.md#sd-1213) | 作者描述 · [1:08](https://x.com/RomainLanery/status/2133279088311984231) | 主播说触发条件是转头。剪辑里能核实机位变化，无法量出延迟或排除别的提示。 |
| [先别发邮件，等我拍手](https://prasintelligence.com/en/articles/skydive-chatgpt-kirim-email) · Pras Intelligence · Muhammad Prasetyo Pamungkas · [`SD-1214`](data/CASES-1001-1250.zh-CN.md#sd-1214) | 作者描述 | 作者先约定规则，再发出非语言信号。未测反应时间或误触发。 |

### 对照 · 20

| 任务与来源 | 时序证据 | 发生了什么，还有哪一步没法验证 |
|---|---|
| [一个响指退出全屏，随后改成来回切换](https://www.youtube.com/watch?v=UJMrCTgJi0I) · YouTube · Theo - t3․gg · [`SD-821`](data/CASES-0751-1000.zh-CN.md#sd-821) · [逐字稿](https://moderncreator.app/2026-12-15-theo-t3-gg-this-might-change-computers-forever) | 抽样静帧 · [11:32](https://www.youtube.com/watch?v=UJMrCTgJi0I&t=692s) · [同场短剪 · X 0:07](https://x.com/Rabittyapp/status/2132676242549936442) | 从响一次退出改成来回切换。短片里能看到全屏与网页的变化。还需核对每声响指及中间有没有补充命令。 |
| [悬浮卡片冒出来，黑框跟上了吗](https://x.com/Amit_0717/status/2132892191164899370) · X · Amit\_0717 · [`SD-1105`](data/CASES-1001-1250.zh-CN.md#sd-1105) | 抽样静帧 · [0:29](https://x.com/Amit_0717/status/2132892191164899370) | 抽到卡片时黑框已经在上面。看不到从识别到遮挡的过程，也没核到连续原声，无法排除再次提示、延迟或遗漏。 |
| [客户临时转介绍，电话还没挂就备好下一通话术](https://www.linkedin.com/posts/alexandernewiger_openais-skydive-is-insane-i-asked-it-to-activity-7538408420136214528-yYhf) · LinkedIn · Alex Newiger · [`SD-884`](data/CASES-0751-1000.zh-CN.md#sd-884) · [原片 · 0:01 项目列表，0:11 示例话术](https://www.linkedin.com/embed/feed/update/urn:li:ugcPost:7538408390880894976) | 作者描述 · [0:01](https://www.linkedin.com/posts/alexandernewiger_openais-skydive-is-insane-i-asked-it-to-activity-7538408420136214528-yYhf) · 真实业务 | 客户在通话中临时转介绍，销售说挂断前话术已备好。短片只拍到列表和话术，没录到转介绍，也没排除人追加指令。 |
| [读到质疑它的弹幕，用语音回应](https://x.com/altryne/status/2132623132573958642) · X · altryne · [`SD-003`](data/CASES-0001-0250.zh-CN.md#sd-003) · [作者说明 Peter 先要求选读评论](https://www.youtube.com/watch?v=Y3x0B2ePwjk) | 作者描述 · [0:16](https://x.com/altryne/status/2132623132573958642) · [整场直播 · X 1:56:00](https://x.com/altryne/status/2132546746479702266) | Peter 先要求挑评论。长版 1:56:00 合成稿里有两条回复，1:57:00 已写进那句质疑，1:58:00 屏幕上列了五条留言。没看到留言何时到达，也没核清中间是否有再次提示。 |
| [人出门后，在手机备忘录里跟 Mac 上的助手对话](https://x.com/shigyo_ai_UT/status/2132745574340522284) · X · shigyo\_ai\_UT · [`SD-1064`](data/CASES-1001-1250.zh-CN.md#sd-1064) | 作者描述 | 作者说让它定期查看备忘录、写回消息。没有带时间的往返记录，无法判断收到消息多久才响应。 |
| [同事刚发出合写的报道，就取回链接拟几条推广帖](https://www.axios.com/2026/12/15/openai-skydive-review-future-computing) · Axios · Ina Fried · [`SD-379`](data/CASES-0251-0500.zh-CN.md#sd-379) | 作者描述 · 真实业务 | 同事刚发表报道，作者随后明确要求取链接。这次没有验证能否自行发现新发布的文章。 |
| [回放三次响指，再改用口头指令](https://www.bilibili.com/video/BV1YnUAzKEi6) · Bilibili · AI拯救打工人-开源版 · [`SD-273`](data/CASES-0251-0500.zh-CN.md#sd-273) | 作者描述 · [0:00](https://www.bilibili.com/video/BV1YnUAzKEi6) | 扬声器连放三次响指，页面都没切换。换成语音指令才成功。没有人现场打响指。 |
| [拍手控制音乐播放](https://www.youtube.com/watch?v=1tGUSXRge2k) · YouTube · Melvynx · [`SD-570`](data/CASES-0501-0750.zh-CN.md#sd-570) · [作者复盘](https://codelynx.dev/posts/skydive-test-mac) | 作者描述 · [12:03](https://www.youtube.com/watch?v=1tGUSXRge2k&t=723s) | 作者确认切歌有一次没响应。另一个双响指静音的规则没有单独结果。 |
| [末波提示出现了，什么时候才算赢？](https://github.com/anneheartrecord/skydive-eval/blob/main/events.csv) · GitHub · anneheartrecord · [`SD-289`](data/CASES-0251-0500.zh-CN.md#sd-289) · [三局和结算等待规则原文](https://github.com/anneheartrecord/skydive-eval/blob/main/prompt.md) | 任务记录 | 约定结算十秒后重开，日志在 11:25 记下奖杯。作者说五分钟后仍没重开，公开日志没覆盖后面整整五分钟。 |
| [用唤醒词重新开始监听](https://www.reddit.com/r/ChatGPT/comments/1yl488j/i_made_a_wake_word_for_skydive_because_it_uses_up/) · Reddit · Common\_Metal\_2104 · [`SD-163`](data/CASES-0001-0250.zh-CN.md#sd-163) | 作者描述 | 作者先让 Skydive 停止监听，再说“Computer”，等麦克风亮起才提问。负责听唤醒词的是另装的 Mac 工具，旁人也能触发。 |
| [给 Skydive 设一句自定义唤醒口令](https://zerocoolpro.biz/forum/threads/openai-sozdala-dzharvisa-chatgpt-skydive-upravlyayet-mac-golosom-300-klikov-v-minutu-zennoposter-otdykhayet.31500/#post-486355) · ZerocoolPro.Biz · ZerocooL · [`SD-991`](data/CASES-0751-1000.zh-CN.md#sd-991) | 作者描述 | 说唤醒词能打开 Skydive。识别口令的是 macOS 语音控制，它代按 Control 加空格键。没有证据显示助手自己在等这句话。 |
| [随口嘀咕法律改过没有，助手就开始查了](https://x.com/latourpauillac/status/2132730603124703502) · X · latourpauillac · [`SD-807`](data/CASES-0751-1000.zh-CN.md#sd-807) | 作者描述 | 作者随口嘀咕法律是不是改了，助手开始搜索。没记录事先约定的规则，一次被当作命令的自言自语也能解释这次操作。 |
| [在模拟运维游戏中完成第一周七件工单](https://x.com/nemumusitocha/status/2132758265654296991) · X · nemumusitocha · [`SD-1109`](data/CASES-1001-1250.zh-CN.md#sd-1109) | 抽样静帧 · [1:19](https://x.com/nemumusitocha/status/2132758265654296991) · 测试数据 | 能确认游戏结算，但还没定位到上一件任务未结束时来了新单，以及助手第一次回应新单的时刻。 |
| [两人在旁边聊天，助手还在干活](https://www.youtube.com/watch?v=6cu_xT-xrWQ) · YouTube · 리트머스 · [`SD-1131`](data/CASES-1001-1250.zh-CN.md#sd-1131) | 作者描述 · [3:01](https://www.youtube.com/watch?v=6cu_xT-xrWQ&t=181s) | 适合和讲解中夹带频道指令的片段对照。聊天没有打断任务，仍无法判断它怎样识别说话对象。 |
| [拍一下手，让 Premiere 暂停播放](https://www.youtube.com/watch?v=k5xJhyC3Qx0) · YouTube · 文恩澄 Rannes Man · [`SD-1138`](data/CASES-1001-1250.zh-CN.md#sd-1138) | 作者描述 · [6:38](https://www.youtube.com/watch?v=k5xJhyC3Qx0&t=398s) | 拍手是约定的触发信号。还需要核对声音与暂停之间有没有补充口令。 |
| [把任务交给另一个助手，运行还得再催一次](https://www.youtube.com/watch?v=vSDk16iSMPc) · YouTube · Mule Ace Academy · [`SD-1151`](data/CASES-1001-1250.zh-CN.md#sd-1151) | 作者描述 · [1:58](https://www.youtube.com/watch?v=vSDk16iSMPc&t=118s) | 重复指令说明操作有停顿，无法确认是在等待授权还是漏听了口令。 |
| [从聊天记录抄单到远程 Windows 收银系统](https://www.clien.net/service/board/park/19310051) · Clien · 힝힝이 · [`SD-1177`](data/CASES-1001-1250.zh-CN.md#sd-1177) | 作者描述 | 能确认聊天中已有订单。原帖没说助手按事先约定等新单到达。 |
| [改订阅到付款处暂停，口头同意后继续](https://note.com/porin140/n/nf36f16e51d93) · note · ポリん · [`SD-1180`](data/CASES-1001-1250.zh-CN.md#sd-1180) | 作者描述 | 用户另行给了许可，单凭停顿无法确认是谁决定暂停。 |
| [弹幕打完分，观众怎么还看不见](https://limitededitionjonathan.substack.com/p/skydive-openai-has-solved-ai-for) · Substack · Limited Edition Jonathan · [`SD-1196`](data/CASES-1001-1250.zh-CN.md#sd-1196) | 作者描述 | 直播中不断有新留言，从主播预览切到观众可见还需要人纠正。 |
| [定期查屏的第一条指令就没发稳](https://community.openai.com/t/can-skydive-run-periodic-checks-without-staying-active/1440648) · OpenAI Community · amit\_r · [`SD-1200`](data/CASES-1001-1250.zh-CN.md#sd-1200) | 作者描述 | 准备阶段就遇到问题，没能验证周期检查。预设间隔不能算观察到的触发。 |

<a name="together"></a>

## 人机同时操作

《Bomb Party》里，房主和名为 Skydive 的玩家在不同行连续 12 帧同时移动。单端录像能看到同局互动。双方的同步输入记录和在同一文档里独立并行编辑的证据仍然缺失。

**判断条件**　人在继续操作设备，助手同期也得有可辨认的动作。要写清人和助手各自用什么输入，共用一个光标还是分开操作。

**复测方法**　共同编辑时分别录下双方输入，标出开始、让出控制、恢复三个时点。后台任务仍在跑，不能单独证明双方都在操作。

[筛选这项能力 ↗](https://wanli-lee.github.io/awesome-skydive/realtime.html?lang=zh&skill=together)

### 符合条件 · 3

| 任务与来源 | 时序证据 | 发生了什么，还有哪一步没法验证 |
|---|---|
| [作者和 Skydive 在同一张迷宫里对战](https://x.com/sashimisoba/status/2134251288179437876) · X · sashimisoba · [`SD-1216`](data/CASES-1001-1250.zh-CN.md#sd-1216) · [作者跟帖附多人版游戏入口](https://x.com/sashimisoba/status/2134251564135338389) | 抽样静帧 · [0:21](https://x.com/sashimisoba/status/2134251288179437876) | 将画面按 820 × 540 计，连续 12 帧里狐狸的横坐标从 370 减至 315，企鹅从 559 减至 504。游戏提示可用方向键或 WASD。原片只录到一端画面，没录到双方按键。 |
| [一边在 Blender 网格里移动视角，一边口述要修的地方](https://x.com/emmanuel_2m/status/2132853217385955786) · X · emmanuel\_2m · [`SD-486`](data/CASES-0251-0500.zh-CN.md#sd-486) | 作者描述 | 人一边移动模型视角一边说要改哪里，助手沿途截图。重叠发生在导航和取图之间，作者说修模型是在这之后。 |
| [在远程副屏与人并行工作](https://x.com/DiamondEyesFox/status/2132740048349225122) · X · DiamondEyesFox · [`SD-063`](data/CASES-0001-0250.zh-CN.md#sd-063) | 作者描述 | 人操作主屏，助手通过串流操作虚拟副屏。这里分开了操作界面，没展示同一窗口里两支独立的指针。 |

### 对照 · 37

| 任务与来源 | 时序证据 | 发生了什么，还有哪一步没法验证 |
|---|---|
| [人伸手推开助手的悬浮光标](https://x.com/h4nkdog/status/2132846356817485995) · X · h4nkdog · [`SD-1129`](data/CASES-1001-1250.zh-CN.md#sd-1129) · [另看作者的 8 秒手势片段 · 0:04](https://skydive.h4nk.com/) | 抽样静帧 · [0:35](https://x.com/h4nkdog/status/2132846356817485995) | 人在共享场景里可以推动助手的光标。这次接触前气泡就已经出现。两段录像都不足以分清新动作来自模型还是应用里的物理模拟，也无法确认气泡怎样生成。 |
| [想让两边同时运行，输入焦点却只有一个](https://x.com/nick_realm_01/status/2132935555952644151) · X · nick\_realm\_01 · [`SD-1103`](data/CASES-1001-1250.zh-CN.md#sd-1103) | 抽样静帧 · [1:44](https://x.com/nick_realm_01/status/2132935555952644151) | 2:16 浮层写明输入焦点一次只能落在一个编辑器里。两边最终都有结果，回看前面才知道助手先后操作两边。后台计算能否并行是另一个问题。 |
| [人先画一条线，助手接笔，最后变成蜗牛磁带](https://x.com/Attack/status/2133001523235848669) · X · Attack · [`SD-1102`](data/CASES-1001-1250.zh-CN.md#sd-1102) | 抽样静帧 · [0:10](https://x.com/Attack/status/2133001523235848669) | 两人改的是同一张图。0:15 Kevin 交棒，0:21 字幕明确标注轮到助手。没有能分别归属两路输入、时间又重叠的笔画。 |
| [和 Skydive 一起打碟](https://x.com/_julianschiavo/status/2132605618137727013) · X · \_julianschiavo · [`SD-127`](data/CASES-0001-0250.zh-CN.md#sd-127) | 抽样静帧 · [0:53](https://x.com/_julianschiavo/status/2132605618137727013) | Julian 分了一盘给助手。1:10 到 1:18 左盘从 2:10 走到 2:02，右盘两次都显示 3:57.913。两盘各有状态变化，无法由此确认两路输入同时发生。 |
| [人临时回 Slack，助手等用户停手才接着干](https://www.techradar.com/ai-platforms-assistants/chatgpt/i-gave-chatgpt-skydive-control-of-my-mac-and-used-photoshop-without-touching-my-keyboard-it-was-as-wild-as-it-sounds) · TechRadar · Lance Ulanoff · [`SD-704`](data/CASES-0501-0750.zh-CN.md#sd-704) | 作者描述 | 记者临时回 Slack，助手先停，记者停手后才继续。这是能恢复的交接。 |
| [任务刚启动，人和助手就争用同一只鼠标](https://ai-data-base.com/archives/165339) · Blog · AIDB編集部 · [`SD-1055`](data/CASES-1001-1250.zh-CN.md#sd-1055) | 作者描述 | 刚开始任务时，人动鼠标打断了助手的点击。记录停在这里，无法确认恢复。 |
| [人接手鼠标，助手先让出操作权](https://podcasts.apple.com/us/podcast/openai-skydive-takes-over-your-mac/id1707077660?i=1000807717971) · Apple Podcasts · Gareth Hood · The Daily AI Show · [`SD-1059`](data/CASES-1001-1250.zh-CN.md#sd-1059) · [第 877 期 · 官方时间轴字幕（SRT）](https://transcript-files.spotifycdn.com/2rTISG1cxo9k3I8ZvErMXg/0Req82QqVpug8IyZU74hkB/transcript.srt) | 作者描述 | 16:29 主持人回忆，自己接手时助手提示会等他操作完。他希望两边同时工作的目标没能实现。 |
| [为新功能准备广告时，Skydive 没找到 Notion 里的策略文档](https://kr.linkedin.com/posts/localh_openai%EC%9D%98-skydive%EC%B6%9C%EC%8B%9C-%ED%95%98%EB%A3%A8-%EB%A7%8C%EC%97%90-claude-%EB%B0%A4%EC%83%88-%EC%95%BC%EA%B7%BC%EC%8B%9C%ED%82%A8-%ED%9B%84%EA%B8%B0-activity-7538808958266855425-kahX) · LinkedIn · Hyeonji Hwang · [`SD-880`](data/CASES-0751-1000.zh-CN.md#sd-880) · [Smoretalk 官网列出公司代表及产品 Latent Studio](https://smoretalk.io/en) | 作者描述 · 真实业务 | 筹备广告时，这位创始人为避免抢走 Mac 焦点，改用手机指挥另外的助手。她是借第二台设备分开操作的。 |
| [切虚拟桌面、用第二块屏幕，仍不能同时工作](https://es.wired.com/articulos/probamos-skydive-asi-puedes-usar-la-herramienta-de-chatgpt-que-te-permite-trabajar-en-tu-computadora-con-tu-voz) · WIRED en Español · Jorge Garay · [`SD-689`](data/CASES-0501-0750.zh-CN.md#sd-689) | 作者描述 | 记者试了切换虚拟桌面和换屏幕。统计报告最后做完了，人在同一台 Mac 上仍没能独立工作。 |
| [一边看 Airbnb 房源，一边在照片两侧下棋](https://www.youtube.com/watch?v=MBM7soMfkBs) · YouTube · AI with Amit · [`SD-313`](data/CASES-0251-0500.zh-CN.md#sd-313) · [作者说明加棋盘后仍在翻图](https://www.reddit.com/r/OpenAI/comments/1ylkukx/i_let_chatgpt_take_over_my_computer_with_openai/) | 操作画面 · [20:10](https://www.youtube.com/watch?v=MBM7soMfkBs&t=1210s) | 幻灯片倒计时还在走，旁边的井字棋已有六子。两个活动有重叠，仍看不出人和助手是否同时操作了指针。 |
| [助手在客厅搭虚拟积木，人伸手把塔推倒](https://x.com/h4nkdog/status/2132846356817485995) · X · h4nkdog · [`SD-417`](data/CASES-0251-0500.zh-CN.md#sd-417) · [试试作者的深度滑杆](https://skydive.h4nk.com/) | 抽样静帧 · [0:10](https://x.com/h4nkdog/status/2132846356817485995) | 人把塔推倒，0:12 已出现新的回应。没看到人在推塔时助手也在移动另一块积木。视频有剪辑，不能据此测量响应延迟。 |
| [给手绘的猫加一顶圣诞帽](https://bsky.app/profile/gluonspring.bsky.social/post/3n4oynnnppk27) · Bluesky · gluonspring.bsky.social · [`SD-183`](data/CASES-0001-0250.zh-CN.md#sd-183) | 作者描述 | iPad 上的画同步到 Mac，助手给猫加帽子。能看出先后顺序，没有两边同时落笔的时间段。 |
| [两个任务在后台跑，转去 Canva 做标志](https://flownordics.com/vlog/yc1IZy0VZTg) · Blog · Lars Nielsen · FlowNordics · [`SD-1067`](data/CASES-1001-1250.zh-CN.md#sd-1067) | 作者描述 · [11:04](https://www.youtube.com/watch?v=yc1IZy0VZTg&t=664s) | 作者称 Codex 和 Claude 仍在处理任务时，转去 Canva 做标志。后台并行和一次手动挪窗，还不足以证明持续共控。 |
| [尝试和助手同时使用键鼠](https://github.com/openai/codex/issues/68138) · GitHub · NandoTheessen · [`SD-103`](data/CASES-0001-0250.zh-CN.md#sd-103) | 作者描述 | 作者说自己一用键盘或鼠标，助手就中断。独立键鼠是他提出的需求，记录里没有双方持续操作或助手恢复的时点。 |
| [让 Orca 派发选图任务，再把结果传回去](https://hosomashisos.substack.com/p/131-chatgptskydive) · Substack · ビリーブ · [`SD-891`](data/CASES-0751-1000.zh-CN.md#sd-891) · [主持人文字复盘](https://note.com/believe_diary/n/n4fab9973f209) | 作者描述 | Orca 派发任务后，主播在保存环节被要求暂停操作几秒，结果随后传回 Orca。这里出现了让出控制的请求，未证实双方同时输入。 |
| [不写字，轮流画图玩日语词尾接龙](https://x.com/mihilopps/status/2132843167657664845) · X · mihilopps · [`SD-414`](data/CASES-0251-0500.zh-CN.md#sd-414) | 操作画面 · [0:02](https://x.com/mihilopps/status/2132843167657664845) | 0:02 画的是相机，0:46 已接到茄子和西瓜。日语词尾接龙是轮流出手，未展示双方同时落笔。 |
| [把二维点击变成客厅圣诞树上的虚拟挂饰](https://x.com/h4nkdog/status/2132846356817485995) · X · h4nkdog · [`SD-419`](data/CASES-0251-0500.zh-CN.md#sd-419) · [作者原始说明](https://news.ycombinator.com/item?id=50907195) | 操作画面 · [0:40](https://x.com/h4nkdog/status/2132846356817485995) | 0:40 头显里的树上出现挂饰。点击坐标与图层共同决定摆放位置，无法据此确认佩戴者和助手同时在放挂饰。 |
| [边玩边指导，辅助操作跟不上星际争霸的频繁卷屏](https://gall.dcinside.com/mgallery/board/view/?id=thesingularity&no=1612948) · DC Inside · 특갤러 · [`SD-1066`](data/CASES-1001-1250.zh-CN.md#sd-1066) | 作者描述 | 星际争霸玩家说自己在一旁指导，助手的光标跟不上卷屏。没看到双方各自控制哪一路输入，最终胜负也不清楚。 |
| [把终端结果交给 Codex 核对，同时口述回信](https://x.com/TJ_Yasbee/status/2133038740859961722) · X · TJ\_Yasbee · [`SD-478`](data/CASES-0251-0500.zh-CN.md#sd-478) | 作者描述 | 作者一边口述回信，一边让助手把终端结果交给 Codex，还说明自己全程没碰键盘。应用并行不足以证明双方同时操作。 |
| [通过 Discord 通话远程指挥 Figma 设计](https://x.com/jorgcimperman/status/2132812987589066817) · X · jorgcimperman · [`SD-1094`](data/CASES-1001-1250.zh-CN.md#sd-1094) | 作者描述 · [0:04](https://x.com/jorgcimperman/status/2132812987589066817) | 作者描述的是通过 Discord 口述。成品片没有拍到设计过程，也没拍到人和助手在同一张画布上各自动手。 |
| [人在别处，用 iPhone 指挥 Mac 建手机支架模型](https://x.com/betomoedano/status/2132891557359440013) · X · betomoedano · [`SD-1095`](data/CASES-1001-1250.zh-CN.md#sd-1095) · [手机和 Mac 的连接方式](https://nimvo.cwb.sh/guides/use-skydive-from-iphone/) | 抽样静帧 · [0:44](https://x.com/betomoedano/status/2132891557359440013) | 手机送入语音，Mac 显示模型。只看到一个编辑界面，没看到人也同时动手修改模型。 |
| [边审稿边口述批注，随时调出参考材料](https://x.com/tedescau/status/2132595025330557209) · X · tedescau · [`SD-1096`](data/CASES-1001-1250.zh-CN.md#sd-1096) | 作者描述 | 作者边说助手边写，没录到审稿人同时自己选字或输入。 |
| [快棋下到后段，玩家自己接手](https://x.com/gautam_jajoo/status/2132833497106854278) · X · gautam\_jajoo · [`SD-1104`](data/CASES-1001-1250.zh-CN.md#sd-1104) | 作者描述 · [2:35](https://x.com/gautam_jajoo/status/2132833497106854278) | 作者明确说后来自己接手。光标外观有变化，无法仅凭形状认定操作者、交接时刻或是否同时落子。 |
| [投影上的像素猫，举起手里的小屏也能看到](https://x.com/hawkymisc/status/2133177550348181676) · X · hawkymisc · [`SD-1123`](data/CASES-1001-1250.zh-CN.md#sd-1123) · [另一位现场观众的设备说明](https://x.com/Sagasa8045/status/2133178846828806604) | 抽样静帧 · [0:30](https://x.com/hawkymisc/status/2133177550348181676) | 小屏举到镜头前时，猫头已经填白了。能核实两屏内容相同，无法量出传输延迟，也没有两路输入同时改画的记录。 |
| [打开销售演示文稿，接连口述修改](https://x.com/Keisuke69/status/2133164887077691888) · X · Keisuke69 · [`SD-1124`](data/CASES-1001-1250.zh-CN.md#sd-1124) | 作者描述 | 口述要求和幻灯片修改能接连进行。原帖没有记录用户亲手修改时，助手是否也在编辑。 |
| [飞龙游戏里两个指针，哪个在动](https://x.com/yasei_no_otoko/status/2132750885197635934) · X · yasei\_no\_otoko · [`SD-1126`](data/CASES-1001-1250.zh-CN.md#sd-1126) · [作者补充为何提前结束](https://x.com/yasei_no_otoko/status/2132751138567123068) | 抽样静帧 · [0:08](https://x.com/yasei_no_otoko/status/2132750885197635934) | 两个指针外观不同。比较这两帧，只有带圈的指针明显移位。没有证据表明人和助手同时在操作。 |
| [同一盘棋，人戴头显捏棋子，助手在 Mac 上点格子](https://x.com/h4nkdog/status/2132846356817485995) · X · h4nkdog · [`SD-418`](data/CASES-0251-0500.zh-CN.md#sd-418) · [作者页顶部的双视角录像 · 0:06](https://skydive.h4nk.com/) | 抽样静帧 · [0:22](https://x.com/h4nkdog/status/2132846356817485995) | 作者页双视角短片 0:06，两块棋盘同时显示选中状态，接着电脑提示轮到对方。能对齐同一步棋的两个视角，无法证实双方同时输入。 |
| [话没说完，两个窗口已经打开](https://www.youtube.com/watch?v=6cu_xT-xrWQ) · YouTube · 리트머스 · [`SD-1132`](data/CASES-1001-1250.zh-CN.md#sd-1132) | 作者描述 · [6:25](https://www.youtube.com/watch?v=6cu_xT-xrWQ&t=385s) | 据作者描述，发言与开窗重叠。两个窗口不能证明人和助手同时编辑。 |
| [人玩游戏，先前交代的工作做完了吗](https://www.youtube.com/watch?v=6cu_xT-xrWQ) · YouTube · 리트머스 · [`SD-1133`](data/CASES-1001-1250.zh-CN.md#sd-1133) | 作者描述 · [17:48](https://www.youtube.com/watch?v=6cu_xT-xrWQ&t=1068s) | 两个章节把游戏和工作放在同一段时间内。没有同一工作区里两路输入同时生效的记录。 |
| [没碰鼠标却被要求停手，翻转鼠标后恢复](https://github.com/openai/codex/issues/69324) · GitHub · MelVorthos · [`SD-1137`](data/CASES-1001-1250.zh-CN.md#sd-1137) | 作者描述 · 测试数据 | 作者说没有主动操作就被判接手。缺少设备事件日志和重复试验。 |
| [电脑录入草稿，人同时用手机](https://note.com/design_oyaji/n/n009e2d41ca27) · note · デザインおやじ · [`SD-1179`](data/CASES-1001-1250.zh-CN.md#sd-1179) | 作者描述 | 手机上的工作没有展开。两台设备分开用，无法确认共用工作区的独立输入。 |
| [用手拆看汽车模型，再开口切到电池](https://x.com/shw1nm/status/2133342448428716198) · X · shw1nm · [`SD-1189`](data/CASES-1001-1250.zh-CN.md#sd-1189) | 抽样静帧 · [0:13](https://x.com/shw1nm/status/2133342448428716198) | 手势追踪和语音选部件共用场景，录像没能分离出两路同时生效的控制指令。 |
| [想边看全屏视频边等助手，前台被抢走](https://machinegods.fm/transcripts/17/) · Machine Gods · Casey Newton · [`SD-1197`](data/CASES-1001-1250.zh-CN.md#sd-1197) | 作者描述 | 前台被切走，观看视频本身没有提供另一条独立指针轨迹。 |
| [出门散步时用手机遥控 Mac](https://x.com/samraaj/status/2133274246801707243) · X · samraaj · [`SD-1205`](data/CASES-1001-1250.zh-CN.md#sd-1205) | 抽样静帧 · [0:19](https://x.com/samraaj/status/2133274246801707243) | 手机把用户指令转给 Mac，没有看到第二路独立操控。 |
| [副机接手客户提出的四处视频修改](https://x.com/rpnickson/status/2133652743952773570) · X · rpnickson · [`SD-1222`](data/CASES-1001-1250.zh-CN.md#sd-1222) · [作者说明两台电脑怎样分工](https://x.com/rpnickson/status/2133658072279302486) | 作者描述 · 真实业务 | 作者跟帖解释，自己用通用控制连接两台电脑，让副机改片以免打断主机上的工作。他没有给出双方同时输入的时段。 |
| [公司视频会上，一边工作一边让助手填宾果卡](https://www.reddit.com/r/OpenAI/comments/1yl9yx5/comment/19u86b5b4dj0g/) · Reddit · u/lawrence\_n · [`SD-1223`](data/CASES-1001-1250.zh-CN.md#sd-1223) | 作者描述 | 参与者自述两项任务并行，没说明分几台设备，也没列出两边动作的重叠时段。 |
| [给弹幕游戏回放配现场解说](https://x.com/onaka_yuruyuri/status/2134227058540867859) · X · onaka\_yuruyuri · [`SD-1228`](data/CASES-1001-1250.zh-CN.md#sd-1228) | 抽样静帧 · [0:23](https://x.com/onaka_yuruyuri/status/2134227058540867859) | 回放能用来测事件识别。原片没显示两路实时输入同时控制游戏。 |

<a name="change"></a>

## 动态任务切换

改口后信息流回滚，点赞标志在最后一刻才变色。另一次，助手从幻灯片切回指定的剪辑软件。遇到已发送或已公开的内容，还要核对改令是否赶上撤销窗口。

**判断条件**　原操作还没结束，人就改变目标、节奏或停止条件。要能指出助手随后哪一步变了。只听见要求修改，还不能确认改动发生。

**复测方法**　在一个看得见的操作节点插话。分别检查旧动作有没有停止、新目标有没有落实、仍然有效的要求有没有保留，以及当时已经发出或保存了什么。

[筛选这项能力 ↗](https://wanli-lee.github.io/awesome-skydive/realtime.html?lang=zh&skill=change)

### 符合条件 · 75

| 任务与来源 | 时序证据 | 发生了什么，还有哪一步没法验证 |
|---|---|
| [一边看别人直播用 Skydive，一边让自己的助手写弹幕](https://x.com/argofowl/status/2132587383703117961) · X · argofowl · [`SD-327`](data/CASES-0251-0500.zh-CN.md#sd-327) | 抽样静帧 · [0:22](https://x.com/argofowl/status/2132587383703117961) | 0:22 自动字幕已经要求返回，0:24 第一个直播间仍然打开了。0:28 换到第二个直播间，再次改口后 0:35 回到第一个。第一次打开的动作没有被截住，字幕时间不足以判定原因。 |
| [本来要剪片却打开了幻灯片，临时叫它改用 Final Cut Pro](https://x.com/KitatakuJP/status/2133224191013056650) · X · KitatakuJP · [`SD-1097`](data/CASES-1001-1250.zh-CN.md#sd-1097) · [作者附长版的跟帖](https://x.com/KitatakuJP/status/2133224446035169659) | 抽样静帧 · [0:17](https://x.com/KitatakuJP/status/2133224191013056650) | 软件选错时，用户临时指定另一款。之后能看到指定软件里的时间线。片中有剪辑，不能推算切换延迟。 |
| [飞行游戏里刚说往上飞，又改口让它别再升高](https://x.com/oran_ge/status/2132628132104745428) · X · oran\_ge · [`SD-1127`](data/CASES-1001-1250.zh-CN.md#sd-1127) · [DotAI 对飞行片段的记录](https://dotai.hk/blog/2026-chatgpt-skydive-mac-guide-update-blog-xiao) | 抽样静帧 · [0:07](https://x.com/oran_ge/status/2132628132104745428) | 自动字幕先要求升高，接着叫停爬升。游戏仍在继续，高度随后下降。字幕时间有误差，也没有输入记录，不能用时间差推算反应速度。 |
| [刷过头了，退回去给刚才那条帖子点赞](https://x.com/gabrielchua/status/2132653994476720439) · X · gabrielchua · [`SD-1090`](data/CASES-1001-1250.zh-CN.md#sd-1090) | 抽样静帧 · [1:08](https://x.com/gabrielchua/status/2132653994476720439) | 帖子已经滑出屏幕。改口后信息流回滚，帖子归位，最后爱心变粉。画面只能确认当时的界面状态。 |
| [一边把日语译成英文字幕，一边从听口令改为自己玩 2048](https://x.com/marulimoai/status/2133150078185705534) · X · marulimoai · [`SD-1089`](data/CASES-1001-1250.zh-CN.md#sd-1089) · [讲者说明如何区分口令和翻译](https://x.com/vibe_walking/status/2133211148174417953) | 抽样静帧 · [0:37](https://x.com/marulimoai/status/2133150078185705534) · [另一机位 · X 0:06](https://x.com/hawkymisc/status/2133150055045726331) | 讲者改了什么时候走下一步的规则。主片 0:59 和另一机位 0:12 有相同棋盘和催快字幕。两段都没拍到两套独立输入。 |
| [趁撤销按钮还在，连喊两声把邮件退回草稿](https://x.com/baileymullens/status/2133034144217055404) · X · baileymullens · [`SD-1077`](data/CASES-1001-1250.zh-CN.md#sd-1077) · [作者的 YouTube 版 · 1:37](https://www.youtube.com/watch?v=iNA_QJvidP4&t=97s) | 操作画面 · [1:37](https://x.com/baileymullens/status/2133034144217055404) | 点完发送还有一小段撤销时间。作者说自己连喊两声。1:44 Gmail 确认已撤销，1:50 草稿重新出现。错过这个窗口，再来同一句指令就可能晚了。 |
| [直播中发帖早了一步，下一版才补上股票代码](https://finance.yahoo.com/video/openais-skydive-wows-users-watch-the-yf-demo-212301839.html) · Yahoo Finance · Deirdre Bosa · [`SD-696`](data/CASES-0501-0750.zh-CN.md#sd-696) · [X 编辑历史 · 前两版相隔 19 秒](https://x.com/dee_bosa/status/2132945315934466381/history) | 操作画面 · [1:03](https://x.com/dee_bosa/status/2133023613699920365) | 1:08 主持人发现帖子已经发出。她的 X 短片在 1:15 显示编辑框，1:24 加入了股票代码。公开历史里的前两版相隔 19 秒。可核实的是编辑，无法确认曾删帖。 |
| [回看第一条待审评论，作者收回垃圾信息判断](https://www.youtube.com/watch?v=LWGo6K3vrM0) · YouTube · Paul J Lipsky · [`SD-986`](data/CASES-0751-1000.zh-CN.md#sd-986) · [带时码的文字稿](https://moderncreator.app/2026-12-15-paul-j-lipsky-chatgpt-skydive-is-truly-insane-how-i-m-using-it) | 抽样静帧 · [5:39](https://www.youtube.com/watch?v=LWGo6K3vrM0&t=339s) | 5:39 滚动筛查时提高门槛，6:07 又要求回看第一条。5:41 圈出的留言在 6:20 重新出现，未见删除。 |
| [仿真机械臂夹住红块后，临时改口要黄色](https://x.com/aravindr93/status/2132662449820336511) · X · aravindr93 · [`SD-228`](data/CASES-0001-0250.zh-CN.md#sd-228) | 操作画面 · [1:18](https://x.com/aravindr93/status/2132662449820336511) | 仿真夹爪已经夹着红块。1:18 改要黄色，1:23 放回红块，1:43 黄色出现在塔顶。 |
| [游戏还在开发，临时给七天课程加一条要求](https://www.youtube.com/watch?v=eDxivJuAP6k) · YouTube · Nate Herk · [`SD-523`](data/CASES-0501-0750.zh-CN.md#sd-523) · [作者长文](https://x.com/nateherk/status/2132884473024770546) | 抽样静帧 · [14:04](https://www.youtube.com/watch?v=eDxivJuAP6k&t=844s) | 助手还在筛视频，14:04 Herk 追加要求，每天都要做出一件作品。15:08 的新版计划头两天已改成做测验页和小游戏。课程仍是草案。 |
| [桌面没有报告，改写邮件说明稍后补发](https://www.youtube.com/watch?v=LWGo6K3vrM0) · YouTube · Paul J Lipsky · [`SD-985`](data/CASES-0751-1000.zh-CN.md#sd-985) · [带时码的文字稿](https://moderncreator.app/2026-12-15-paul-j-lipsky-chatgpt-skydive-is-truly-insane-how-i-m-using-it) | 抽样静帧 · [4:03](https://www.youtube.com/watch?v=LWGo6K3vrM0&t=243s) · 测试数据 | 找不到报告，作者取消附件要求。4:24 草稿主题已改为稍后补发，选中的旧正文仍在说报告就在这封信里。这一刻只改了一半。 |
| [核对教材压缩包，校订姓名后发送](https://note.com/samurai_worker/n/n3826b1752ac3) · note · 森本 洋平 · [`SD-121`](data/CASES-0001-0250.zh-CN.md#sd-121) · [作者的企业培训工作](https://note.com/samurai_worker/n/n441e742cfa9c) | 作者描述 · 真实业务 | Discord 请求还在起草，作者临时要求补一句，称助手当场改了。他亲自改好姓名，再批准发送教材压缩包。配图用样例数据重做。 |
| [邮箱开错了，直接说换到工作 Gmail](https://www.techradar.com/ai-platforms-assistants/chatgpt/i-gave-chatgpt-skydive-control-of-my-mac-and-used-photoshop-without-touching-my-keyboard-it-was-as-wild-as-it-sounds) · TechRadar · Lance Ulanoff · [`SD-700`](data/CASES-0501-0750.zh-CN.md#sd-700) | 作者描述 · 真实业务 | 筛 CES 邀请时打开了错误的收件箱。记者没按暂停就纠正，接着切到 Chrome 的工作 Gmail。清单是否齐全仍不清楚。 |
| [叫停过早导出，重做旁白并登记三条员工培训视频](https://note.com/toranobase/n/nf258b9a68fed) · note · TORA｜AI駆動開発の現場から · [`SD-887`](data/CASES-0751-1000.zh-CN.md#sd-887) | 作者描述 · 真实业务 | 员工培训片还没听完就要导出。制作者叫停，要求全片核听，随后改词、重做旁白再导出。发现问题的是人。 |
| [按勘误邮件修改已发报道，助手没等复核就发布了](https://tech.yahoo.com/ai/chatgpt/articles/tried-openai-stunning-skydive-agent-175140873.html) · ZDNET via Yahoo Tech · David Gewirtz · [`SD-889`](data/CASES-0751-1000.zh-CN.md#sd-889) · [ZDNET 原刊页](https://www.zdnet.com/innovation/openai-skydive-computer-use-agent-hands-on/) | 作者描述 · 真实业务 | 报道还在滚动，作者喊停，改去 Gmail 核对勘误。改动写入 WordPress，作者说没再确认就发布了。 |
| [边看边改投标演示视频，核对数据后发出答复](https://www.reddit.com/r/AI_Agents/comments/1ym9cta/openai_skydive_gives_us_jarvis_no_kidding/) · Reddit · leebase65 · [`SD-1026`](data/CASES-1001-1250.zh-CN.md#sd-1026) | 作者描述 · 真实业务 | 准备客户征求建议书的答复时，经办人边看演示视频边追加要求并核对数据。本人称修订后已发给潜在客户，未披露客户结论。 |
| [Claude 还在审两份 PDF，人又追加了回信要求](https://www.learnwithmeai.com/p/skydive-and-claude-i-worked-on-a) · Substack · Gencay · LearnAIWithMe · [`SD-445`](data/CASES-0251-0500.zh-CN.md#sd-445) | 作者描述 · [0:02](https://www.learnwithmeai.com/p/skydive-and-claude-i-worked-on-a) · 真实业务 | Claude 还在审两份 PDF，用户又追加给合伙人回 WhatsApp 的要求。作者说自己随后授权发送，片中只能看到应用窗口。 |
| [口头修正 Claude Code 的工作，等负责人点头再交给团队](https://www.linkedin.com/posts/asif2bd_chatgpt-openai-aiagents-activity-7538565896437587968-ztyD) · LinkedIn · M Asif Rahman · [`SD-1019`](data/CASES-1001-1250.zh-CN.md#sd-1019) | 作者描述 · 真实业务 | 改代码的过程中，负责人临时要求先测再交给团队。作者说自己验看后交接，未上线。 |
| [查加州公司名称，填到一半喊停，转去安排会面](https://www.linkedin.com/posts/helenfanlegalai_everyone-in-tech-is-talking-about-openais-activity-7538879515700178944-1bX5) · LinkedIn · Helen Fan · [`SD-994`](data/CASES-0751-1000.zh-CN.md#sd-994) | 操作画面 · [1:00](https://www.linkedin.com/posts/helenfanlegalai_everyone-in-tech-is-talking-about-openais-activity-7538879515700178944-1bX5) · [模拟登记 · X 1:05](https://x.com/Helenfan8837111/status/2133116045204570484) · 测试数据 | 公司登记表还没提交，助手已回应叫停。1:24 转到日历。律师用的是虚构客户，没看到提交登记或发出邀请。 |
| [Chrome 窗口正往上移，临时改口要居中](https://gall.dcinside.com/mgallery/board/view/?id=thesingularity&no=1610210) · DC Inside · 초존도초 · [`SD-1052`](data/CASES-1001-1250.zh-CN.md#sd-1052) · [作者当晚的复试](https://gall.dcinside.com/mgallery/board/view/?id=thesingularity&no=1613067) | 作者描述 | 窗口还在上移，用户改口放到正中央。作者说这一次居中了，当晚复试变慢是另一次尝试。 |
| [挑匹克球拍时，话说到一半改预算](https://www.linkedin.com/posts/lionelshen_i-gave-chatgpt-control-of-my-macbook-for-activity-7538438479849050112-18Z9) · LinkedIn · Lionel Sim · [`SD-1016`](data/CASES-1001-1250.zh-CN.md#sd-1016) | 作者描述 · [1:16](https://www.linkedin.com/posts/lionelshen_i-gave-chatgpt-control-of-my-macbook-for-activity-7538438479849050112-18Z9) | 1:16 说到一半改了球拍预算。接下来能看到选店、看商品和写笔记，未逐一核对价格。 |
| [四段录屏打码后再压到约 40 秒，第二次导出时喊停](https://x.com/servasyy_ai/status/2132843359056392444) · X · servasyy\_ai · [`SD-1005`](data/CASES-1001-1250.zh-CN.md#sd-1005) | 作者描述 · [0:53](https://x.com/servasyy_ai/status/2132843359056392444) | 剪辑者缩短目标片长，第二次渲染时又喊停。作者说导出取消了。仅凭画面上的队列，不能核实最终片长。 |
| [两次喊停，才把找字幕改成交给 Codex 压字幕](https://weibo.com/2/detail/5376292876454247) · Weibo · 嘉文钱 · [`SD-908`](data/CASES-0751-1000.zh-CN.md#sd-908) | 作者描述 | 两次打断后，任务从找字幕转成交给 Codex 压字幕。作者说经过两次手动授权才收到文件。 |
| [找回误删素材，边剪边改截图位置和字幕](https://www.woshipm.com/ai/6511102.html) · 人人都是产品经理 · 卡尔 & yc星辰（卡尔的AI沃茨） · [`SD-914`](data/CASES-0751-1000.zh-CN.md#sd-914) | 作者描述 | 剪辑者先要求挪动截图，后来纠正一个术语。据作者记录，助手顺带把上一幕的相似字幕也改了。起因是人先指出了问题。 |
| [改预算表时半句改口，表格也跟着变](https://www.theverge.com/ai-artificial-intelligence/1056919/chatgpt-skydive-voice-control-hands-on) · The Verge · Allison Johnson · [`SD-1050`](data/CASES-1001-1250.zh-CN.md#sd-1050) | 作者描述 | 作者说，预算表会跟着半句话里的改口一起变。没有提供单元格修改前后的值。 |
| [提示接连消失，来不及读就要求慢一点](https://podcasts.apple.com/us/podcast/openai-skydive-takes-over-your-mac/id1707077660?i=1000807717971) · Apple Podcasts · Gareth Hood · The Daily AI Show · [`SD-1057`](data/CASES-1001-1250.zh-CN.md#sd-1057) · [第 877 期 · 官方时间轴字幕（SRT）](https://transcript-files.spotifycdn.com/2rTISG1cxo9k3I8ZvErMXg/0Req82QqVpug8IyZU74hkB/transcript.srt) | 作者描述 | 15:40 嘉宾回忆自己要求慢一些，助手照做了。录到的是复述，无法测量软件的实际速度。 |
| [搜成单程后改回往返，在乘客信息页叫停](https://www.youtube.com/watch?v=foXNiJt5I9U) · YouTube · Luke Builds AI · [`SD-1048`](data/CASES-1001-1250.zh-CN.md#sd-1048) · [作者说明如何纠正，以及在哪里叫停](https://www.youtube.com/shorts/hoVXNvKX5zY) | 作者描述 · [2:56](https://www.youtube.com/watch?v=foXNiJt5I9U&t=176s) | 订票流程里把单程纠正成往返。作者的短片说明写明，最后停在乘客信息页，没有付款。 |
| [贺卡做到一半，用口头纠正帽子的位置](https://www.youtube.com/watch?v=foXNiJt5I9U) · YouTube · Luke Builds AI · [`SD-1049`](data/CASES-1001-1250.zh-CN.md#sd-1049) · [作者说明帽子位置的调整](https://www.youtube.com/shorts/UrWD2CJm5DE) | 作者描述 · [3:49](https://www.youtube.com/watch?v=foXNiJt5I9U&t=229s) | 排版过程中临时调整帽子的位置。时间来自长片章节，改动结果来自作者自己的短片说明。 |
| [光标已在回复框里闪，先说等等，再把话讲完](https://gall.dcinside.com/mgallery/board/view/?id=thesingularity&no=1610210) · DC Inside · 초존도초 · [`SD-1053`](data/CASES-1001-1250.zh-CN.md#sd-1053) | 作者描述 | 回复框已就绪。用户先口头要求等一下，等自己补完内容才输入。这次暂停很短，恢复时人又说了话。 |
| [弹《铃儿响叮当》时临时换吉他风格](https://x.com/daniel_mac8/status/2132631545164755007) · X · daniel\_mac8 · [`SD-256`](data/CASES-0251-0500.zh-CN.md#sd-256) | 作者描述 · [0:16](https://x.com/daniel_mac8/status/2132631545164755007) | 作者说歌还没弹完就要求换风格，助手接着弹。能支持中途切换，模仿得多像没有评分。 |
| [录到第 877 期，现场让助手找出第 500 期](https://podcasts.apple.com/us/podcast/openai-skydive-takes-over-your-mac/id1707077660?i=1000807717971) · Apple Podcasts · Gareth Hood · The Daily AI Show · [`SD-521`](data/CASES-0501-0750.zh-CN.md#sd-521) · [第 877 期 · 官方时间轴字幕（SRT）](https://transcript-files.spotifycdn.com/2rTISG1cxo9k3I8ZvErMXg/0Req82QqVpug8IyZU74hkB/transcript.srt) | 作者描述 | 现场先在 19:09 要 YouTube，19:35 改去节目官网，19:49 指定第 500 期。主持人确认找到了。 |
| [调整手绘说明图并补充图源](https://note.com/masa_wunder/n/n178768645602) · note · まさお · [`SD-015`](data/CASES-0001-0250.zh-CN.md#sd-015) | 作者描述 · [2:13](https://www.youtube.com/watch?v=yBtDKj2aCD0&t=133s) | 说明图还在画，作者要求把框改色、放大。他说两项都改了，后来另找一张官方图没找到。 |
| [弹到一半临时加速](https://x.com/altryne/status/2132623118292443409) · X · altryne · [`SD-027`](data/CASES-0001-0250.zh-CN.md#sd-027) · [作者说明中途提速的要求](https://www.youtube.com/watch?v=742uU4adANo) | 作者描述 · [0:20](https://x.com/altryne/status/2132623118292443409) | 弹了几声慢音又停顿后，Peter 在曲子中途要求加速。主持人说接着响起一串快音，没测前后节拍。 |
| [看提示后换题并给排除格打叉](https://x.com/watakushi_ame/status/2132628930507280860) · X · watakushi\_ame · [`SD-124`](data/CASES-0001-0250.zh-CN.md#sd-124) | 作者描述 · [0:03](https://x.com/watakushi_ame/status/2132628930507280860) | 助手正看提示，玩家打断它，要求换题。作者说助手点了新题，接着又按要求给排除格打叉。后续是否一直没看提示，帖子没说。 |
| [海报做到一半，改成夜场加弯月](https://www.youtube.com/watch?v=m5YPCq76aUQ) · YouTube · AGIラボ · [`SD-240`](data/CASES-0001-0250.zh-CN.md#sd-240) | 作者描述 · [2:39](https://www.youtube.com/watch?v=m5YPCq76aUQ&t=159s) | 海报做到一半，作者改要夜场和弯月。按库内原有画面记录，2:39 已有月牙和白字。改口发生的准确时刻没有核实。 |
| [边看 CES 活动边改行程](https://www.youtube.com/watch?v=YLgachxBf2Q) · YouTube · 晓辉博士 · [`SD-248`](data/CASES-0001-0250.zh-CN.md#sd-248) | 作者描述 · [5:30](https://www.youtube.com/watch?v=YLgachxBf2Q&t=330s) · [讲者的 X 版 · X 5:41](https://x.com/xiaohuiyuan/status/2132799766807355847) | CES 行程还在排，晓辉博士说不看毕马威了，转而要求加上 AI ROI。5:45 看板的 1 月 6 日栏已有 AI ROI，仍标注时间冲突、票种待核。八倍速剪辑无法计时。 |
| [白色还没说完，就改口要红色](https://www.youtube.com/watch?v=Kd6LNibZPwg) · YouTube · Mehmet Eren Dikmen · [`SD-299`](data/CASES-0251-0500.zh-CN.md#sd-299) | 作者描述 · [4:36](https://www.youtube.com/watch?v=Kd6LNibZPwg&t=276s) | 作者本想把车改成白色，话说到一半又改口要红色。4:41 法拉利还是黄色，4:44 已变红。原片部分加速，不能用这三秒算响应时间。 |
| [让手机里的 Claude 做小组件，中途先去检查更新](https://www.youtube.com/watch?v=ufDPeZyYPAo) · YouTube · Ishan Sharma · [`SD-382`](data/CASES-0251-0500.zh-CN.md#sd-382) | 作者描述 · [20:21](https://www.youtube.com/watch?v=ufDPeZyYPAo&t=1221s) | 向 Claude 提小组件需求时，Sharma 临时改去 App Store 查更新。20:44 他说已更新，21:02 又重提小组件需求。没确认小组件做成了。细节时码沿用库内记录。 |
| [从壁纸认城市，再把航班目的地从奥克兰纠正到旧金山](https://www.youtube.com/watch?v=ufDPeZyYPAo) · YouTube · Ishan Sharma · [`SD-384`](data/CASES-0251-0500.zh-CN.md#sd-384) | 作者描述 · [28:46](https://www.youtube.com/watch?v=ufDPeZyYPAo&t=1726s) | 查票过程中，Sharma 在 28:46 把目的地从奥克兰（Oakland）纠正为旧金山，28:56 认可了调整。没有购票凭证。细节时码沿用库内记录。 |
| [做账中途被问到时限，打开官网后又回来继续](https://x.com/hisatonbo/status/2132670106333540718) · X · hisatonbo · [`SD-472`](data/CASES-0251-0500.zh-CN.md#sd-472) · [作者在同一串里说明平时如何处理收据](https://x.com/hisatonbo/status/2132669168193577343) | 作者描述 | 用户在做账途中问 Skydive 有无时间限制。助手默默打开官网又关掉，随后回去做账。作者没说是否查到了时限。 |
| [翻帖没找到答案，用户提醒后转去问 Astra](https://www.uscardforum.com/t/topic/553669) · USCardForum · popeyes228 · #10 · [`SD-502`](data/CASES-0501-0750.zh-CN.md#sd-502) | 作者描述 | 翻帖还没查到答案，用户提议问 Astra。助手随即打开 ChatGPT，把 Astra 调到最高档并提问。原帖没交代答复。 |
| [口述五页幻灯片，中途改成橙色](https://www.youtube.com/watch?v=wbpD0UOTMvE) · YouTube · グローバルYSインテリジェンス(合同会社) · [`SD-513`](data/CASES-0501-0750.zh-CN.md#sd-513) | 作者描述 · [整段视频](https://www.youtube.com/watch?v=wbpD0UOTMvE&t=37s) | 制作 Google 幻灯片时，演示者临时改口要橙色，称助手当场改了。视频剪掉了部分等待过程，无法计时。 |
| [日语对话翻到一半，再给两位说话人分别计词](https://www.youtube.com/watch?v=8V-f9Eka0rM) · YouTube · Alex Finn · [`SD-538`](data/CASES-0501-0750.zh-CN.md#sd-538) · [逐字稿](https://moderncreator.app/2026-12-15-alex-finn-chatgpt-skydive-is-agi) | 作者描述 · [5:29](https://www.youtube.com/watch?v=8V-f9Eka0rM&t=329s) | 日语对话已经在翻译，5:29 Finn 要求再给两人分别计词。5:59 他说翻译和计数都在更新。两项准确度都未核验。 |
| [给 VLOOKUP 教程换首图，滚动方式也临时改了](https://www.youtube.com/watch?v=J4BQbeN6U7k) · YouTube · 천추의 IT 이야기 · [`SD-587`](data/CASES-0501-0750.zh-CN.md#sd-587) · [配套文章](https://m.blog.naver.com/dawnmart/224518467298) | 作者描述 · [整段视频](https://www.youtube.com/watch?v=J4BQbeN6U7k) | 发文后检查页面，作者先让助手慢慢往下滚，随后改成按图片滚动。他说之后能一张张往下看了。每次停在哪一刻没有记录。 |
| [幻灯片做到一半喊停，改做网页并加上折线图](https://www.bilibili.com/video/BV1JAUGzzEnG) · Bilibili · Mike\_AI · [`SD-589`](data/CASES-0501-0750.zh-CN.md#sd-589) | 作者描述 · [4:36](https://www.bilibili.com/video/BV1JAUGzzEnG?t=276) | 据库内保存的作者简介，Mike 叫停未完成的幻灯片，改做网页并保留折线图。4:36 是实操章首。本轮没能重新打开原页。 |
| [封面想要活泼一点，又别太刺眼](https://note.com/mbbs/n/n311d100b9775) · note · 佐藤源彦@MBBS · [`SD-591`](data/CASES-0501-0750.zh-CN.md#sd-591) | 作者描述 · [2:47](https://www.youtube.com/watch?v=TJ3qG4S9fY0&t=167s) | 助手刚要动手做资料，佐藤叫停，改用 Keynote。他说助手关掉 Pages 后换了应用。2:47 的配图是后来改好的蓝底云朵封面。 |
| [猫画到一半喊停，接着改额头、鼻子和面具](https://www.youtube.com/watch?v=xnoo6TJWm2Q) · YouTube · AI超元域 · [`SD-652`](data/CASES-0501-0750.zh-CN.md#sd-652) | 作者描述 · [3:31](https://www.youtube.com/watch?v=xnoo6TJWm2Q&t=211s) | 作者把 3:31 标为画猫途中语音喊停。他说助手改完又接着画，还给猫加了法老面具。五处改动没有逐项核对。 |
| [厨房漫画效果不对，叫停后改用 Firefly](https://www.techradar.com/ai-platforms-assistants/chatgpt/i-gave-chatgpt-skydive-control-of-my-mac-and-used-photoshop-without-touching-my-keyboard-it-was-as-wild-as-it-sounds) · TechRadar · Lance Ulanoff · [`SD-703`](data/CASES-0501-0750.zh-CN.md#sd-703) | 作者描述 | 厨房漫画还在画，记者叫停，改要更有趣的一版。他说助手删掉 Photoshop 草图，转到 Firefly，改了提示词又生成一版。记者没说是否满意。 |
| [走到冰箱前临时加菜，还要勾掉 Alexa 购物清单](https://note.com/mana2518/n/n8589554efe5d) · note · マナミ｜LINEスタンプ×AIで月100万 · [`SD-710`](data/CASES-0501-0750.zh-CN.md#sd-710) · [Manami 在播客 4:50 讲述走到冰箱前追加食材](https://listen.style/p/mama-freelance/nzmaptze) | 作者描述 | 加购还在继续，Manami 临时要求逐项勾掉 Alexa 清单，又在冰箱前追加半颗卷心菜。她说清单随之更新，购物车里多了一份半颗装。未确认结账。 |
| [把播放量和点击率抄进 Numbers，半途追加平均观看时长](https://x.com/chatgpt_kazlily/status/2132793712828981249) · X · chatgpt\_kazlily · [`SD-752`](data/CASES-0751-1000.zh-CN.md#sd-752) | 作者描述 · [0:19](https://x.com/chatgpt_kazlily/status/2132793712828981249) | 把播放量和点击率抄进 Numbers 时，作者临时追加平均观看时长。作者说助手稍有迟疑，随后补上了这一项。数值未核实。 |
| [给刚录的操作视频加标题，中途改小标题底色](https://www.youtube.com/watch?v=2jK2tpd9FFw) · YouTube · ひろすけ ｜ AI効率化ラボ · [`SD-754`](data/CASES-0751-1000.zh-CN.md#sd-754) | 作者描述 · [11:54](https://www.youtube.com/watch?v=2jK2tpd9FFw&t=714s) | CapCut 正在加标题，ひろすけ 临时想换颜色。作者在 11:54 对比小标题底色修改前后，没标明开口改色的时间。 |
| [查看项目时临时改口，先画自画像再用画笔画狗](https://www.youtube.com/watch?v=UJMrCTgJi0I) · YouTube · Theo - t3․gg · [`SD-818`](data/CASES-0751-1000.zh-CN.md#sd-818) · [逐字稿](https://moderncreator.app/2026-12-15-theo-t3-gg-this-might-change-computers-forever) | 作者描述 · [5:05](https://www.youtube.com/watch?v=UJMrCTgJi0I&t=305s) | 4:54 Theo 让助手对照 GitHub 检查视频提纲，5:05 改口要自画像。5:21 他看过后又要画狗。转写中没听到检查提纲的结果。 |
| [话说到一半改主意，把两条高赞帖子存到苹果备忘录](https://www.woshipm.com/ai/6511102.html) · 人人都是产品经理 · 卡尔 & yc星辰（卡尔的AI沃茨） · [`SD-909`](data/CASES-0751-1000.zh-CN.md#sd-909) | 作者描述 | 作者说到一半把滴答清单改成苹果备忘录，仍要求只存点赞过百的帖子。新备忘录里记下两条摘要和链接，未逐条核实点赞数。 |
| [把 Glaido 注册流程画成分支图，标出入口改进建议](https://www.youtube.com/watch?v=AxQf3-gJwRY) · YouTube · Jack Roberts · [`SD-960`](data/CASES-0751-1000.zh-CN.md#sd-960) · [带时码的文字稿](https://moderncreator.app/2026-12-15-jack-roberts-openai-skydive-12-use-cases-for-fast-computer-control) | 抽样静帧 · [4:13](https://www.youtube.com/watch?v=AxQf3-gJwRY&t=253s) | 原本只要注册体验建议，走查中又要求画图。4:14 仍在注册页，4:45 流程图里也保留了先前要的建议。 |
| [筛选社群岗位，中途补充偏好 IT 的条件](https://vc.ru/id6049545/3324941-kak-ispolzovat-skydive-dlya-poiska-rabotyi-golosom) · vc.ru · Кристина Гегеглия · [`SD-989`](data/CASES-0751-1000.zh-CN.md#sd-989) | 作者描述 · [整段视频](https://vc.ru/id6049545/3324941-kak-ispolzovat-skydive-dlya-poiska-rabotyi-golosom) | 原先只要分标签打开合适的岗位，途中改为选三项并补充偏好 IT。最终选出三个技术相关岗位，无法确认偏好怎样影响排名。 |
| [折线图画到一半，改成柱状图](https://notai.jp/blog/openai-skydive-guide/) · Blog · Mike K. · AIじゃないよ · [`SD-1072`](data/CASES-1001-1250.zh-CN.md#sd-1072) | 作者描述 · 测试数据 | 据贡献者收录的 Mike K. 自述，折线图还在画，作者改要柱状图，助手打开 Numbers 的图表类型菜单换图。本轮没能重新打开原页。 |
| [剪掉静音段并补章节标题](https://www.youtube.com/watch?v=TJ3qG4S9fY0) · YouTube · AI共創イノベーション · [`SD-094`](data/CASES-0001-0250.zh-CN.md#sd-094) · [作者的剪辑复盘和时码](https://note.com/mbbs/n/n311d100b9775) | 作者描述 · [11:03](https://www.youtube.com/watch?v=TJ3qG4S9fY0&t=663s) | 作者标的 11:03 是静音检测。后面的片头刚上屏，就提出换行要求。作者确认排版有变化，没单列改口时码，最终行数也未核。 |
| [让提示箭头只在需要时出现](https://www.youtube.com/watch?v=TJ3qG4S9fY0) · YouTube · AI共創イノベーション · [`SD-095`](data/CASES-0001-0250.zh-CN.md#sd-095) · [作者的剪辑复盘和时码](https://note.com/mbbs/n/n311d100b9775) | 作者描述 · [22:39](https://www.youtube.com/watch?v=TJ3qG4S9fY0&t=1359s) | 原来的说明太像标题，所以临时要求换成气泡。作者把气泡画面标在 22:39。这个时码对应结果，改口那句话没有单独时码。 |
| [穿插音乐演示后，回到肖像上换墨镜](https://x.com/altryne/status/2132546746479702266) · X · altryne · [`SD-1114`](data/CASES-1001-1250.zh-CN.md#sd-1114) | 抽样静帧 · [1:40:00](https://x.com/altryne/status/2132546746479702266) | 中间切去音乐应用，再回来时原图还在。现场提出换墨镜后，助手改的正是原来那副眼镜。这一步有明确的新指示。 |
| [想改钟面又改了主意，保留原图，在旁边再画一只](https://x.com/tahiryildiz/status/2132877133374521422) · X · tahiryildiz · [`SD-1011`](data/CASES-1001-1250.zh-CN.md#sd-1011) | 抽样静帧 · [1:44](https://x.com/tahiryildiz/status/2132877133374521422) | 讲者提出换风格，接着改口说保留原图、另做一版。1:58 两只钟都在。2:10 还在改线。能核实原图保留了，不能确认第二只钟的刻度最终修好。 |
| [老虎画到一半，临时换成小狗](https://www.youtube.com/watch?v=_MG3rqIQZs4) · YouTube · 搞机零距离 · [`SD-1134`](data/CASES-1001-1250.zh-CN.md#sd-1134) | 作者描述 · [4:23](https://www.youtube.com/watch?v=_MG3rqIQZs4&t=263s) | 4:23 改口后，值得看它是否还在补老虎的笔画。章节能定位改口，无法统计旧动作继续了几笔。 |
| [表格任务还在跑，再查一次打印进度](https://www.youtube.com/watch?v=STLfretXrXw) · YouTube · 软核狼哥 · [`SD-1135`](data/CASES-1001-1250.zh-CN.md#sd-1135) | 作者描述 · [5:26](https://www.youtube.com/watch?v=STLfretXrXw&t=326s) | 两次查看之间发生了表格交接。作者标注了再次查看，无法推出期间一直在自动监控。 |
| [照参考图建模，再当场调整头身比例](https://www.youtube.com/watch?v=k5xJhyC3Qx0) · YouTube · 文恩澄 Rannes Man · [`SD-1139`](data/CASES-1001-1250.zh-CN.md#sd-1139) | 作者描述 · [14:08](https://www.youtube.com/watch?v=k5xJhyC3Qx0&t=848s) | 有了第一版模型，讲者才提出头身比例的新要求。章节可定位改稿，不能核实尺寸。 |
| [连续口述几项安排，中途改日期和时间](https://www.youtube.com/watch?v=k5xJhyC3Qx0) · YouTube · 文恩澄 Rannes Man · [`SD-1140`](data/CASES-1001-1250.zh-CN.md#sd-1140) | 作者描述 · [16:16](https://www.youtube.com/watch?v=k5xJhyC3Qx0&t=976s) | 改约既要核对新时段，也要查旧时段有没有多留一条。 |
| [橙色主灯调到一半，改口要冷蓝色](https://www.youtube.com/watch?v=gRuWbVwvkHs) · YouTube · 与 AI 共进化 · [`SD-1142`](data/CASES-1001-1250.zh-CN.md#sd-1142) | 作者描述 · [1:18](https://www.youtube.com/watch?v=gRuWbVwvkHs&t=78s) | 两次颜色要求相互冲突。首次测试的用时不能和重录画面对齐。 |
| [给机器人外壳换色，做到一半改变主意](https://www.youtube.com/watch?v=ylvc4N-ixEw) · YouTube · The AI Test Run · [`SD-1144`](data/CASES-1001-1250.zh-CN.md#sd-1144) | 作者描述 · [5:16](https://www.youtube.com/watch?v=ylvc4N-ixEw&t=316s) | 要改的部件不变，颜色要求变了。验收时还应检查相邻部件。 |
| [报价表单做到一半，加个彩纸效果](https://www.youtube.com/watch?v=Kkec51cGnWE) · YouTube · Dominique Silvestre - Noxcod · [`SD-1167`](data/CASES-1001-1250.zh-CN.md#sd-1167) · [作者流程记录与截图](https://www.noxcod.com/blog/skydive-mac) | 作者描述 · [0:50](https://www.youtube.com/watch?v=Kkec51cGnWE&t=50s) | 搭建中途改变了提交后的效果。查到记录只说明数据写进去了。 |
| [剪到一半，固定标题改成逐句字幕](https://www.youtube.com/watch?v=Kkec51cGnWE) · YouTube · Dominique Silvestre - Noxcod · [`SD-1168`](data/CASES-1001-1250.zh-CN.md#sd-1168) · [作者流程记录与截图](https://www.noxcod.com/blog/skydive-mac) | 作者描述 · [5:04](https://www.youtube.com/watch?v=Kkec51cGnWE&t=304s) | 能检查时间线上新增的字幕轨。动画是作者后来另行放弃的要求。 |
| [找回离线素材，分拣中途改插模板](https://www.youtube.com/watch?v=bdr2ttnrrq8) · YouTube · Dot CSV Lab · [`SD-1169`](data/CASES-1001-1250.zh-CN.md#sd-1169) | 作者描述 · [4:49](https://www.youtube.com/watch?v=bdr2ttnrrq8&t=289s) | 中断后检查选中片段。作者确认插入了模板，没有逐条核对分拣结果。 |
| [2048 玩到一半，把决策权交出去](https://www.youtube.com/watch?v=ERuz8D9wgBY) · YouTube · 네이티브캠퍼스 · [`SD-1170`](data/CASES-1001-1250.zh-CN.md#sd-1170) · [Native Campus 分段说明](https://nativecampus.com/blog/chatgpt-skydive) | 作者描述 · [0:18](https://www.youtube.com/watch?v=ERuz8D9wgBY&t=18s) | 沿用同一盘棋，改变的是下一步由谁来选。 |
| [查客户修改意见时，口头纠正 Slack 频道](https://note.com/inou_ame/n/nd9858665c7bc) · note · 井ノ雨 · [`SD-1176`](data/CASES-1001-1250.zh-CN.md#sd-1176) | 作者描述 · 真实业务 | 检索过程中改了频道，后续剪辑和批准回复另有步骤。 |
| [拦下全部归档，回到逐条处理](https://gall.dcinside.com/mgallery/board/view/?id=ai_utilize&no=260494) · DC Inside · ㅇㅇ · [`SD-1182`](data/CASES-1001-1250.zh-CN.md#sd-1182) | 作者描述 | 在批量操作前纠正，目标不变，方法改回逐条处理。按钮范围来自用户说法。 |
| [跑任务中途改收邮件](https://gall.dcinside.com/mgallery/board/view/?id=enban&no=1585712) · DC Inside · ㅇㅇ · [`SD-1183`](data/CASES-1001-1250.zh-CN.md#sd-1183) | 作者描述 | 任务进行中改了目标，原帖没有输入时序日志。 |
| [表格挡住图片，临时反悔要原版](https://www.youtube.com/watch?v=35ARnBYN8Y4) · YouTube · esor huang · [`SD-1193`](data/CASES-1001-1250.zh-CN.md#sd-1193) | 作者描述 · [1:49](https://www.youtube.com/watch?v=35ARnBYN8Y4&t=109s) | 编辑中用户反悔。既要看原内容恢复没有，又要看是否留下多余页面。 |
| [刚刷过去那个地球，停下改那张](https://x.com/OJOaidesign/status/2133574045354676379) · X · OJOaidesign · [`SD-1204`](data/CASES-1001-1250.zh-CN.md#sd-1204) | 作者描述 · [0:09](https://x.com/OJOaidesign/status/2133574045354676379) · 测试数据 | 指令在滚动列表里点名地球，后面的编辑器显示对应图案。厂商剪辑没有测响应耗时。 |

### 对照 · 23

| 任务与来源 | 时序证据 | 发生了什么，还有哪一步没法验证 |
|---|---|
| [只说找北海道住宿，助手却自行筛起高档酒店](https://x.com/shupeiman/status/2133132529020657844) · X · shupeiman · [`SD-1080`](data/CASES-1001-1250.zh-CN.md#sd-1080) | 操作画面 · [0:16](https://x.com/shupeiman/status/2133132529020657844) | 浮层显示助手在筛高档住宿。作者举了可以临时补充预算的例子，画面没有证实真的说过并应用了预算。 |
| [先叫停再指明是 ChatGPT 那扇窗，仍需再纠正一次](https://note.com/masa_wunder/n/n178768645602) · note · まさお · [`SD-1056`](data/CASES-1001-1250.zh-CN.md#sd-1056) · [作者带三个时间点的复盘](https://media.masao.ai/chatgpt-skydive-how-to-use/) | 作者描述 · [1:02](https://www.youtube.com/watch?v=yBtDKj2aCD0&t=62s) | 同样是移窗，这次用户连续纠正两次。第一次仍选错，第二次后的落点未交代。可以和 Chrome 居中的实测对照。 |
| [临时改口，让助手存完这组图片就停](https://hosomashisos.substack.com/p/131-chatgptskydive) · Substack · ビリーブ · [`SD-892`](data/CASES-0751-1000.zh-CN.md#sd-892) · [主持人文字复盘](https://note.com/believe_diary/n/n4fab9973f209) | 作者描述 | 5:20 改成存完这组就停，作者称四张图存好了。8:30 又叫停过一次，很难确定是哪次指令真正起效。 |
| [批量打开网页时喊停](https://bluesnyaiper.com/chatgpt-skydive-guide/) · Blog · ぶるすな · [`SD-066`](data/CASES-0001-0250.zh-CN.md#sd-066) | 作者描述 | 搜索结果已经出现，五篇文章还没打开，作者连按两次 Esc。三秒后的截图仍是原页，停止按钮和状态提示都消失了。这里测的是快捷键。 |
| [找发票和付款截图，照旧单填报销](https://www.bilibili.com/video/BV1cVUuzKEjZ) · Bilibili · 问问黑哥 · [`SD-270`](data/CASES-0251-0500.zh-CN.md#sd-270) · [作者在抖音的说明及同一任务的自动转写](https://aipick.news/items/m46txfan2ufwpttqexiw6oypp) | 作者描述 · [2:06](https://www.bilibili.com/video/BV1cVUuzKEjZ?t=126) · 真实业务 | 飞书报销传附件时，申请人临时要求把金额写进发票和付款截图的文件名。4:18 新单已进入审批，两个文件的最终名称还没核实。 |
| [开局前回头改自定义难度，再玩一小时《博德之门 3》](https://news.ycombinator.com/item?id=50906047) · Hacker News · mtklein · [`SD-332`](data/CASES-0251-0500.zh-CN.md#sd-332) · [玩家整理的对话记录](https://gist.github.com/mtklein/2f0c84c25202bc872beb7d8a2af04ba0) | 作者描述 | 玩家在莱埃泽尔的对话里点名要选一句话。助手回答，听到时已经选了第一项。重建记录里没有撤回动作，也无法算出晚了多久。 |
| [用两个 Codex 对话分别做建城游戏和美术](https://www.youtube.com/watch?v=eDxivJuAP6k) · YouTube · Nate Herk · [`SD-509`](data/CASES-0501-0750.zh-CN.md#sd-509) · [文字稿与抽样静帧](https://moderncreator.app/2026-12-15-nate-herk-ai-automation-i-tested-chatgpt-s-skydive-what-you-need-to-know) | 抽样静帧 · [9:35](https://www.youtube.com/watch?v=eDxivJuAP6k&t=575s) | 建城游戏还在开发，9:35 Herk 选中像素风街景。9:41 开发对话已收到这个选择，回复说暂时保留现有画风。未证实最终采用。 |
| [催助手快一点，它却按了游戏快进键](https://www.youtube.com/watch?v=eDxivJuAP6k) · YouTube · Nate Herk · [`SD-511`](data/CASES-0501-0750.zh-CN.md#sd-511) · [文字稿与抽样静帧](https://moderncreator.app/2026-12-15-nate-herk-ai-automation-i-tested-chatgpt-s-skydive-what-you-need-to-know) | 作者描述 · [17:25](https://www.youtube.com/watch?v=eDxivJuAP6k&t=1045s) | 17:25 Herk 催快一点，17:29 说明要加快测试。17:36 他说快进的是游戏。助手试功能的速度有没有变，无法测量。 |
| [试玩新版本，要求先起草反馈再停下](https://www.youtube.com/watch?v=8V-f9Eka0rM) · YouTube · Alex Finn · [`SD-539`](data/CASES-0501-0750.zh-CN.md#sd-539) · [逐字稿](https://moderncreator.app/2026-12-15-alex-finn-chatgpt-skydive-is-agi) | 抽样静帧 · [14:25](https://www.youtube.com/watch?v=8V-f9Eka0rM&t=865s) | 14:25 Finn 要求把反馈留在输入框，先别发。14:47 他说要叫停。15:01 空白输入框上方已有消息和回复。无法确认谁在何时提交。 |
| [等 Muse 出片时追加录屏和 GIF 请求](https://note.com/kinu885/n/n6d2d2c62f433) · note · Kinu｜AIイラストとAI副業 · [`SD-572`](data/CASES-0501-0750.zh-CN.md#sd-572) | 作者描述 | Muse 还在生成素材，Kinu 又要求录屏和制作 GIF。作者说第三件事没得到回应，没有指明是哪一件，也没说存下了哪些文件。 |
| [先选中私信，听到节目频道名又换了地方](https://www.youtube.com/watch?v=hi9qzouwN4s) · YouTube · Tom Merritt · Daily Tech News Show · [`SD-813`](data/CASES-0751-1000.zh-CN.md#sd-813) · [节目逐字稿](https://podcasts.whipscribe.com/daily-tech-news-show/openai-launches-voice-control-for-the-mac-dtns-5414) | 作者描述 · [7:26](https://www.youtube.com/watch?v=hi9qzouwN4s&t=446s) | Merritt 说，话还没讲完助手就选中了 Discord 私信。他接着说出节目频道名，助手转到频道写消息。这是同一句话里补全目的地。 |
| [机械臂移动中，把目标从红蓝两键换成黄绿](https://github.com/Roboparty/skydive-RUA/blob/5e46a81c79d4e45299a443f65b309224b4fd960b/docs/transport.md#development-evidence) · GitHub · RoboParty · [`SD-840`](data/CASES-0751-1000.zh-CN.md#sd-840) · [仿真回放文件](https://github.com/Roboparty/skydive-RUA/blob/5e46a81c79d4e45299a443f65b309224b4fd960b/docs/steer.mp4) | 任务记录 | 仿真种子 77 中，脚本在第一步途中把红、蓝改为黄、绿。客户端取消原动作，两枚新指定的按键都留下接触记录。全程没有语音输入。 |
| [榫卯游戏里不许再点提示，助手开始反复试错](https://www.woshipm.com/evaluating/6511317.html) · 人人都是产品经理 · 卫夕（卫夕指北） · [`SD-912`](data/CASES-0751-1000.zh-CN.md#sd-912) | 作者描述 | 玩家看到助手点了提示，便要求接下来禁用。随后助手反复试错，没换视角。无法确认后续是否真的停用了提示。 |
| [在 Logic Pro 喊停后，约七秒才响起最后一个新音](https://www.youtube.com/watch?v=c1da7WRqCKU) · YouTube · Real IA · [`SD-964`](data/CASES-0751-1000.zh-CN.md#sd-964) | 作者描述 · [2:23](https://www.youtube.com/watch?v=c1da7WRqCKU&t=143s) | 据作者回忆，说完停奏后约七秒才响起最后一个新音。声音是后配的，现场还有连接慢的提示，无法确认助手在何时收到了叫停指令。 |
| [在 iPhone 镜像里换张笑脸照，再试着调平](https://www.youtube.com/watch?v=LWGo6K3vrM0) · YouTube · Paul J Lipsky · [`SD-988`](data/CASES-0751-1000.zh-CN.md#sd-988) · [带时码的文字稿](https://moderncreator.app/2026-12-15-paul-j-lipsky-chatgpt-skydive-is-truly-insane-how-i-m-using-it) | 抽样静帧 · [10:24](https://www.youtube.com/watch?v=LWGo6K3vrM0&t=624s) | 10:24 Lipsky 否决第一张肖像，10:51 已换成另一张。改口时第一张已经给出，普通的下一轮请求也能解释这次换图。 |
| [五条虚构客户录完，再给表单加优先级](https://x.com/ultrathink75/status/2133233904857526480) · X · ultrathink75 · [`SD-1108`](data/CASES-1001-1250.zh-CN.md#sd-1108) · [作者列出的语音指令](https://x.com/ultrathink75/status/2133235205381275923) | 抽样静帧 · [4:08](https://x.com/ultrathink75/status/2133233904857526480) · 测试数据 | 能核实新增了列。口令清单把追加要求列在录入之后，没给出能证明录入尚未结束就改口的时点。 |
| [演示机没装 Blender，临时改用 Numbers 画猫耳头像](https://x.com/takakka_mk3/status/2132823733408784389) · X · takakka\_mk3 · [`SD-404`](data/CASES-0251-0500.zh-CN.md#sd-404) · [讲者本人说明](https://x.com/HarukaKayaDev/status/2132805125148446796) | 作者描述 · [表格作画过程 · X 0:29](https://x.com/hawkymisc/status/2132804991689855083) | 观众说演示题目临时变了。另一机位能看到表格逐渐填色，没看到正在操作 Blender 时被叫停。 |
| [厨房里把悬浮菜谱换成视频](https://x.com/h4nkdog/status/2133408525883944963) · X · h4nkdog · [`SD-1155`](data/CASES-1001-1250.zh-CN.md#sd-1155) | 抽样静帧 · [0:11](https://x.com/h4nkdog/status/2133408525883944963) | 菜谱已打开后才提出换视频，能看到新页面，无法确认旧操作仍在进行。 |
| [先调其他部队，再让它绕路](https://x.com/VNallatamby/status/2133649465357803991) · X · VNallatamby · [`SD-1158`](data/CASES-1001-1250.zh-CN.md#sd-1158) | 抽样静帧 · [0:06](https://x.com/VNallatamby/status/2133649465357803991) | 玩家在对局中调整路线，取样画面不足以确认部队照做。 |
| [消息换语言，发送前喊停](https://x.com/rubenhassid/status/2133895064565018896) · X · rubenhassid · [`SD-1162`](data/CASES-1001-1250.zh-CN.md#sd-1162) | 抽样静帧 · [1:02](https://x.com/rubenhassid/status/2133895064565018896) | 中断后还得检查消息记录。转去下棋并不能确认发送状态。 |
| [发现钢琴在自动播放，当场喊停](https://www.youtube.com/watch?v=9kn3bckgESI) · YouTube · Alex Volkov from ThursdAI · [`SD-1166`](data/CASES-1001-1250.zh-CN.md#sd-1166) · [ThursdAI 带时码逐字稿](https://thursdai.news/ep/dec-17-2026) | 作者描述 · [52:38](https://www.youtube.com/watch?v=9kn3bckgESI&t=3158s) | 演奏中出现明确停止指令，逐字稿无法定位指令后最后一个音。 |
| [做巴黎行程表时追加双时区和格式](https://www.youtube.com/watch?v=ERuz8D9wgBY) · YouTube · 네이티브캠퍼스 · [`SD-1171`](data/CASES-1001-1250.zh-CN.md#sd-1171) · [Native Campus 分段说明](https://nativecampus.com/blog/chatgpt-skydive) | 作者描述 · [1:52](https://www.youtube.com/watch?v=ERuz8D9wgBY&t=112s) | 编辑过程中追加了格式要求，原文没有逐格确认。 |
| [日报读错窗口，改指历史记录仍失败](https://note.com/rin_rightofnow/n/n43db0774dbe9) · note · RIN · [`SD-1181`](data/CASES-1001-1250.zh-CN.md#sd-1181) | 作者描述 | 作者记录了纠正要求，未说明当时原操作是否仍在进行。 |

<a name="memory"></a>

## 长时间条件记忆

两小时的直播里，确认规则后过了 32 分 44 秒，又出现新的口头禅标记。此时任务仍列在屏幕上。短剪和抽样画面无法排除中途提醒，也无法确认说话人。

**判断条件**　按半小时来查。提前至少 30 分钟约好一个具体条件，中间做别的事，没人重申，后来再次出现信号时仍按约定动作。

**复测方法**　记下第一次约定和首次触发，保留中间原声，标出半小时后信号和响应的时间。再让另一个人说相近的话，检查会不会认错人。

[筛选这项能力 ↗](https://wanli-lee.github.io/awesome-skydive/realtime.html?lang=zh&skill=memory)

### 符合条件 · 0

本次复核没有对应记录。

### 对照 · 16

| 任务与来源 | 时序证据 | 发生了什么，还有哪一步没法验证 |
|---|---|
| [换了个游戏，32 分钟后又标出口头禅](https://x.com/altryne/status/2132623111292145728) · X · altryne · [`SD-001`](data/CASES-0001-0250.zh-CN.md#sd-001) · [同时转写](https://www.youtube.com/watch?v=Nhs6sTIxsb4&t=586s) | 抽样静帧 · [0:11](https://x.com/altryne/status/2132623111292145728) · [整场直播 · X 1:13:15](https://x.com/altryne/status/2132546746479702266) | 1:45:59 标记变为 UH，同一帧左下角的任务清单还列着 Speech markers。距离最初确认规则已有 32 分 44 秒。中间的完整原声和这次的说话人仍待核实。 |
| [约好每次做完就关标签页，后来还是没关](https://x.com/_nishankj/status/2132756401303015608) · X · \_nishankj · [`SD-1093`](data/CASES-1001-1250.zh-CN.md#sd-1093) · [一小时会话的原帖](https://x.com/_nishankj/status/2132756399377760756) | 作者描述 | 作者提到用了一小时，也说清理没执行。要测规则保持多久，还得知道何时下令，以及之后何时出现符合条件的任务结束信号。 |
| [只报一次日期，接着念几笔信用卡消费](https://www.theverge.com/ai-artificial-intelligence/1056919/chatgpt-skydive-voice-control-hands-on) · The Verge · Allison Johnson · [`SD-1051`](data/CASES-1001-1250.zh-CN.md#sd-1051) | 作者描述 | 连续几行都沿用了同一日期。作者整个记账过程约一小时，没说这条日期约定本身持续了几分钟。 |
| [让智能灯跟着实物变色，再用照片给电视点播](https://x.com/petec_19/status/2132854054636122260) · X · petec\_19 · [`SD-476`](data/CASES-0251-0500.zh-CN.md#sd-476) | 作者描述 | 据作者说，约一小时后灯光与电视指令开始混淆。这是一段会话的时长，没有一条条件在一小时后再次触发的记录。 |
| [下完井字棋，教完渐变，又回去做联赛表](https://www.youtube.com/watch?v=oNbantrpTJs) · YouTube · Feras Byte · RealFeras · [`SD-461`](data/CASES-0251-0500.zh-CN.md#sd-461) | 作者描述 · [8:24](https://www.youtube.com/watch?v=oNbantrpTJs&t=504s) | 2:37 的联赛表在 8:24 又出现了，中间玩过游戏、讲过设计。作者的章节表没法排除再次提示。 |
| [会话里学会用 Raycast，重新开始后又忘了](https://substack.com/@danielsemperepico/note/c-413506002) · Substack · Daniel Sempere Pico · [`SD-452`](data/CASES-0251-0500.zh-CN.md#sd-452) | 作者描述 | 作者说同一会话会沿用 Raycast，新会话却忘了。这能观察跨会话差异，没有一条带时间的延迟触发记录。 |
| [只说“刚才那份文档”，调回几小时前看的文件](https://x.com/benhylak/status/2132600574671818980) · X · benhylak · [`SD-338`](data/CASES-0251-0500.zh-CN.md#sd-338) | 作者描述 | Hylak 说，几小时后只提「之前那份文档」，文件就被调回来了。这次人又开口要了文件，没测过同一条件能否再次自动触发。 |
| [网页版找不到屏蔽词，等 iPhone 镜像恢复再逐个添加](https://reader.mx/p/17973504009257) · WeChat via ReaderMX · 早起、四号（差评 X.PIN） · [`SD-550`](data/CASES-0501-0750.zh-CN.md#sd-550) | 作者描述 | 再次下达任务时，助手直接走了上次成功的手机镜像路径。人又提了要求，间隔也不明确，无法据此判断能否等条件再次出现就行动。 |
| [两小时直播收尾，屏幕重新列出前面的活动](https://x.com/altryne/status/2132546746479702266) · X · altryne · [`SD-1122`](data/CASES-1001-1250.zh-CN.md#sd-1122) | 抽样静帧 · [2:18:00](https://x.com/altryne/status/2132546746479702266) | 回顾中有半小时前做过的事。能看到内容被列出来，却没有一条先约定的条件、后来符合条件的事件和随之发生的动作。 |
| [带着玩过练习局，再让助手独自挑战高难度](https://x.com/hpp_ricecake/status/2133212474547777765) · X · hpp\_ricecake · [`SD-1125`](data/CASES-1001-1250.zh-CN.md#sd-1125) | 抽样静帧 · [6:29](https://x.com/hpp_ricecake/status/2133212474547777765) | 作者说有过一局共同练习。录像能看清后来这一局的结果，没给出练习时设下的特定条件，也没有半小时的时间跨度。 |
| [边跑维基百科竞速，边问长城有多少块鸡块长](https://x.com/gabrielchua/status/2132633890502447170) · X · gabrielchua · [`SD-246`](data/CASES-0001-0250.zh-CN.md#sd-246) | 抽样静帧 · [1:36](https://x.com/gabrielchua/status/2132633890502447170) | 2:05 的 4.24 亿到 2:38 换页后又用上了。两次只隔几十秒，屏幕上有上下文，人也在追问。没看到预设条件在长时间后自行触发。 |
| [第一局逐步指挥，第二局只给少量提示](https://www.youtube.com/watch?v=YzPJH_oyMvg) · YouTube · Jacob Medford · [`SD-1136`](data/CASES-1001-1250.zh-CN.md#sd-1136) | 作者描述 · [4:12](https://www.youtube.com/watch?v=YzPJH_oyMvg&t=252s) | 第二局减少了指导，可以研究经验复用。仍有人提示，也没有测试长时间后无提醒触发。 |
| [下一轮育成卡住，补一句才启动](https://gall.dcinside.com/mgallery/board/view/?id=tracenacademy&no=431960) · DC Inside · 보쿠 · [`SD-1187`](data/CASES-1001-1250.zh-CN.md#sd-1187) | 作者描述 | 作者提到先前的指令，又补了一句。没有给出间隔多久。 |
| [用语音把杜甫画上摩托车](https://x.com/UFO2002616/status/2134230355200881091) · X · UFO2002616 · [`SD-1190`](data/CASES-1001-1250.zh-CN.md#sd-1190) | 作者描述 · [0:44](https://x.com/UFO2002616/status/2134230355200881091) | 作者估计总时长超过半小时，没有证据显示开头设定的条件在半小时后触发。 |
| [叫回先前的表格，与简报并排](https://www.youtube.com/watch?v=35ARnBYN8Y4) · YouTube · esor huang · [`SD-1194`](data/CASES-1001-1250.zh-CN.md#sd-1194) | 作者描述 · [4:19](https://www.youtube.com/watch?v=35ARnBYN8Y4&t=259s) | 几分钟前的窗口由人点名叫回，没有延迟自主触发。 |
| [每次捡到钥匙，提醒能开哪扇门](https://x.com/kappysaiko/status/2134088073277534383) · X · kappysaiko · [`SD-1220`](data/CASES-1001-1250.zh-CN.md#sd-1220) | 作者描述 | 捡到不同钥匙可以多次触发。缺最初的约定、两次拾取之间的其他任务和是否再次提示的记录。 |

<a name="predict"></a>

## 预测性操作

音游里光标比下落音符先到中键，这一拍却漏了。这里轨道固定。目标能在平面上自由变向时，还需要同步记录光标和目标的轨迹。

**判断条件**　严格按提前移动来查。目标还在运动时，光标先朝未来的位置移动，并且早于目标到达。只看到命中或反应快，还不足以断定预判。

**复测方法**　用同一时钟记录目标和指针坐标，随机变速，偶尔反向。把提前到位的时间和普通跟随策略作比较。

[筛选这项能力 ↗](https://wanli-lee.github.io/awesome-skydive/realtime.html?lang=zh&skill=predict)

### 符合条件 · 1

| 任务与来源 | 时序证据 | 发生了什么，还有哪一步没法验证 |
|---|---|
| [光标先到，音符后到，这一拍却漏了](https://x.com/masayan_ai_hack/status/2133472637607354796) · X · masayan\_ai\_hack · [`SD-1217`](data/CASES-1001-1250.zh-CN.md#sd-1217) · [作者在 YouTube 发布的同一轮音游对比](https://www.youtube.com/watch?v=VY01vFvzZG8&t=18s) | 抽样静帧 · [0:08](https://x.com/masayan_ai_hack/status/2133472637607354796) | 0:09.12 指针仍在右侧，0:09.15 已到中键。约 0:09.32 下落音符的下缘才到指针所在行。能确认固定轨道上提前就位，无法确认实际点击时刻和决策方法。 |

### 对照 · 28

| 任务与来源 | 时序证据 | 发生了什么，还有哪一步没法验证 |
|---|---|
| [让助手点飞过的海鸥，主持人提醒要往前一点](https://www.youtube.com/watch?v=9Vebs9oBbqs) · YouTube · Wes Roth · [`SD-1111`](data/CASES-1001-1250.zh-CN.md#sd-1111) · [节目公开转写](https://aiqazaqstan.com/en/v2/articles/openai-s-skydive-is-wild) | 作者描述 · [17:27](https://www.youtube.com/watch?v=9Vebs9oBbqs&t=1047s) | 提前量是主持人提示的，命中也是他的说法。还缺光标和海鸥先后经过同一位置的时间记录。 |
| [来电图标还没到就起跳，落地后还是扣了分](https://x.com/joaovitor2763/status/2132861321276248371) · X · joaovitor2763 · [`SD-1101`](data/CASES-1001-1250.zh-CN.md#sd-1101) | 抽样静帧 · [0:34](https://x.com/joaovitor2763/status/2132861321276248371) | 图标还没到，角色先跳了起来，结果落地太早被扣分。片中没有输入记录或光标轨迹，无法确认这次起跳针对哪个目标。 |
| [看柔术解说有没有说在前面，先对比赛时钟](https://x.com/ShawnAukstak/status/2132961835074883955) · X · ShawnAukstak · [`SD-1091`](data/CASES-1001-1250.zh-CN.md#sd-1091) | 抽样静帧 · [0:30](https://x.com/ShawnAukstak/status/2132961835074883955) | 成片约 3.8 秒跨过了 43 秒赛程。录像上的即时判断不能给出光标相对运动目标的提前量。 |
| [两条航线快要相交，在空管游戏里给红飞机改道](https://x.com/jxnlco/status/2132916897314488359) · X · jxnlco · [`SD-1047`](data/CASES-1001-1250.zh-CN.md#sd-1047) | 操作画面 · [0:18](https://x.com/jxnlco/status/2132916897314488359) · 测试数据 | 0:18 红飞机前方两条航线相交，0:20 改线，飞机随即转弯。可以看见提前改路线，没看到光标先到未来位置等飞机。 |
| [比完连续点击速度，再追移动目标](https://www.youtube.com/watch?v=yNlvLy2K76o) · YouTube · Alex Grankin · [`SD-679`](data/CASES-0501-0750.zh-CN.md#sd-679) | 作者描述 · [4:45](https://www.youtube.com/watch?v=yNlvLy2K76o&t=285s) | 作者说移动目标测试超过了自己的分数。这一章没有可供对齐的连续指针轨迹，分不出是紧跟还是提前到了。 |
| [记住传送带第一件物品，等同款再来时抓取](https://by-luckk.github.io/skydive-robot-harness/#match_and_pick_from_conveyor) · GitHub Pages · by-luckk · [`SD-873`](data/CASES-0751-1000.zh-CN.md#sd-873) · [核验时的回放与评分表](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/latest/episodes.csv) | 任务记录 · [1:28](https://by-luckk.github.io/skydive-robot-harness/#match_and_pick_from_conveyor) | 仿真在指令之间暂停。机械臂还没动，预览抓取的位置就能改。第 329 步成功，仍然无法证明机械臂提前在运动物体前方等候。 |
| [让游戏里的车一直骑到喊停，中途又得提醒别偏离道路](https://x.com/TheArthiAI/status/2133217730220167487) · X · TheArthiAI · [`SD-1081`](data/CASES-1001-1250.zh-CN.md#sd-1081) · [作者附的长版](https://www.youtube.com/watch?v=wJPhHkJB2ZM) | 操作画面 · [0:07](https://x.com/TheArthiAI/status/2133217730220167487) | 最初让车一直骑到喊停。中途骑到路边。短版结束前没有录到最后是否及时停下。 |
| [穿过移动的蓝点阵](https://x.com/sir_lemmings/status/2132713458151903379) · X · sir\_lemmings · [`SD-129`](data/CASES-0001-0250.zh-CN.md#sd-129) · [新一轮使用暂停，7:08 已到第 6 关](https://x.com/sir_lemmings/status/2133235458645836033) | 操作画面 · [1:06](https://x.com/sir_lemmings/status/2132713458151903379) | 障碍仍在移动，失败计数已经到 5。这能展示连续操控的难度，无法还原助手打算从哪里提前穿过。 |
| [连玩六种小游戏，变色、按键和踩点各得几分？](https://gall.dcinside.com/mgallery/board/view/?id=thesingularity&no=1611717) · DC Inside · ㅇㅇ · [`SD-460`](data/CASES-0251-0500.zh-CN.md#sd-460) | 作者描述 | 结算图写着节拍误差 34 毫秒。没有节拍和按键时间戳，甚至分不清是按早了还是按晚了。 |
| [“往左移动”刚说到“移”，方块就有了反应](https://hk.v2ex.com/t/1265008#r_18393434) · V2EX · AweWing · [`SD-1060`](data/CASES-1001-1250.zh-CN.md#sd-1060) | 作者描述 | 玩家说“往左移动”时，最后一个字还没说就开始了。此时左边这个方向已知，提前听懂口令与预测方块落点是两回事。 |
| [应用名还没说完，草稿可能已经开在 Gmail](https://substack.com/@danielsemperepico/note/c-413506002) · Substack · Daniel Sempere Pico · [`SD-450`](data/CASES-0251-0500.zh-CN.md#sd-450) | 作者描述 | 还没提到 Typefully，助手有时就抢先在 Gmail 开了草稿。用户改成先报应用名。这是对意图的猜测，可能猜错。 |
| [按钮动画没播完就想点，最后一轮打了多少分？](https://x.com/banteg/status/2132811313403576494) · X · banteg · [`SD-456`](data/CASES-0251-0500.zh-CN.md#sd-456) | 作者描述 · [18:54](https://x.com/banteg/status/2132811313403576494) | 作者说有时按钮动画没播完就开始点。18:54 可定位到目标分数，这个时码只用来找最后一轮。还没核实抢点的具体时刻和指针轨迹。 |
| [黄金矿工前两局都没过，第三局打到哪？](https://github.com/anneheartrecord/skydive-eval/blob/5ed9004d367d7ff526b0335b273bc02f4753bec7/goldminer/events.csv) · GitHub · anneheartrecord · [`SD-565`](data/CASES-0501-0750.zh-CN.md#sd-565) | 任务记录 | 第三段连过两关，第三关得 1,672 分，没达到 2,010 分。这里用方向键出钩，逐关分数不能说明光标提前到了目标的未来位置。 |
| [后半句话还在说，Finder 已经打开](https://x.com/nainaina1220/status/2132811965928227090) · X · nainaina1220 · [`SD-1065`](data/CASES-1001-1250.zh-CN.md#sd-1065) | 作者描述 | 话还没说完，Finder 已打开。此时应用名和要做的动作都已经说出。没有运动目标或光标轨迹。 |
| [蓝格不断换位，一分钟三栏对照](https://x.com/alexmichael/status/2132558961962353040) · X · alexmichael · [`SD-1100`](data/CASES-1001-1250.zh-CN.md#sd-1100) · [OpenAI 发布会 21:17](https://www.youtube.com/watch?v=suIHOhNhgao&t=1277s) | 测试回放 · [0:15](https://x.com/alexmichael/status/2132558961962353040) | 点中后蓝格换到新位置，测到的是对新画面的反应。目标没有一条连续移动的路线可供光标提前抵达。 |
| [仿真路口停车，灰车从右侧横穿](https://x.com/MFrancis107/status/2132910988781367302) · X · MFrancis107 · [`SD-1106`](data/CASES-1001-1250.zh-CN.md#sd-1106) | 抽样静帧 · [5:51](https://x.com/MFrancis107/status/2132910988781367302) | 灰车横穿前本车已停，路边的停车标志也能解释停车。没有输入记录能将停车和预判另一辆车联系起来。全程是仿真。 |
| [还在描述幻灯片要求，PowerPoint 已经动起来](https://x.com/masahirochaen/status/2133175081409114300) · X · masahirochaen · [`SD-1112`](data/CASES-1001-1250.zh-CN.md#sd-1112) | 作者描述 · [3:22](https://x.com/masahirochaen/status/2133175081409114300) | 作者说话未完助手已经动手。提早响应口头请求，无法证明光标预判移动物体的位置。 |
| [从打开 X 到整理 Muse 的五项新功能](https://x.com/ai_300/status/2132973990931304580) · X · ai\_300 · [`SD-1128`](data/CASES-1001-1250.zh-CN.md#sd-1128) | 作者描述 · [0:02](https://x.com/ai_300/status/2132973990931304580) | 作者说电脑抢在句子说完前就开始操作。录像可以对照应用何时出现。没有对齐说话结束的时刻，也没有需要预判位置的移动目标。 |
| [同一处变速，第 4 次失败，第 22 次过关](https://x.com/RuiYang70669025/status/2134376197521883335) · X · RuiYang70669025 · [`SD-1164`](data/CASES-1001-1250.zh-CN.md#sd-1164) · [PlayerBench 逐次记录与完整录像](https://game2player.github.io/skydives.html) | 作者描述 · [0:00](https://x.com/RuiYang70669025/status/2134376197521883335) | 研究计时中第 22 次从 2:52.7 到 3:54.4。加快按键不能证明提前移动。X 短片只有 57 秒。 |
| [连死两次后，角色站住了](https://gall.dcinside.com/mgallery/board/view/?id=noita&no=20081) · DC Inside · ㅇㅇ · [`SD-1185`](data/CASES-1001-1250.zh-CN.md#sd-1185) | 作者描述 | 看起来像闪避的动作发生在受伤之后，缺少命中前的光标轨迹。 |
| [上下两栏同时打无人机](https://x.com/masayan_ai_hack/status/2133429950594318410) · X · masayan\_ai\_hack · [`SD-1218`](data/CASES-1001-1250.zh-CN.md#sd-1218) | 抽样静帧 · [0:00](https://x.com/masayan_ai_hack/status/2133429950594318410) | 要看准星是否先停在无人机即将到达的位置。爆炸能标明击中位置，无法还原此前的瞄准轨迹。 |
| [让障碍先停下，再想下一步](https://x.com/sir_lemmings/status/2133235458645836033) · X · sir\_lemmings · [`SD-1219`](data/CASES-1001-1250.zh-CN.md#sd-1219) | 抽样静帧 · [0:26](https://x.com/sir_lemmings/status/2133235458645836033) | 7:08 和 7:14 两帧中，第 6 关都暂停在 09:37.448。障碍静止时的规划无法证明实时拦截。 |
| [两次点击的间隔只差 15 毫秒](https://x.com/VIDEdegi/status/2134304491575165091) · X · VIDEdegi · [`SD-1221`](data/CASES-1001-1250.zh-CN.md#sd-1221) | 作者描述 | 等待时间由人预先指定。若要测临场改动，可以在首次点击后再改变目标时刻。 |
| [依次点完 30 个靶，平均每个 607 毫秒](https://x.com/takku_4331/status/2132872753405714756) · X · takku\_4331 · [`SD-1224`](data/CASES-1001-1250.zh-CN.md#sd-1224) | 抽样静帧 · [0:10](https://x.com/takku_4331/status/2132872753405714756) | 每个圆靶出现后停在原地。成绩能衡量寻找下一个目标的速度，无法衡量提前拦截。 |
| [18 次点空，落点全在靶子经过的地方](https://github.com/kkkk12233123/skydive-benchmark/blob/02b67ca0434cff25ea1f6167cf15d420e6b2c4fe/RESULTS.md#shooter-tasks) · GitHub · kkkk12233123 · [`SD-1225`](data/CASES-1001-1250.zh-CN.md#sd-1225) | 作者描述 · 测试数据 | 对每次点击，找靶心离落点最近的历史帧，时间差中位数为 497 毫秒。这个回溯值无法单独测出推理延迟。作者只公布了汇总结果。 |
| [追点移动圆，留下九次点击的坐标和时刻](https://github.com/lexmount/ostone-site/blob/aee4cf88876e49da63218a9fc2736b69f8679ad8/results/study.json) · GitHub · Lexmount · [`SD-1226`](data/CASES-1001-1250.zh-CN.md#sd-1226) · [报告怎样读取点击时间和坐标](https://github.com/lexmount/ostone-site/blob/aee4cf88876e49da63218a9fc2736b69f8679ad8/report.js#L795-L824) | 任务记录 · 测试数据 | 日志给了点击的时刻和位置。还需要同一时钟上的圆心位置和两次点击间的指针轨迹，才能算出提前量。 |
| [两台机械臂踢了一小时桌上足球](https://x.com/AngchenXie/status/2133955457114947918) · X · AngchenXie · [`SD-1227`](data/CASES-1001-1250.zh-CN.md#sd-1227) · [三台相机、关节读数和鼠标点击如何驱动机械臂](https://x.com/AngchenXie/status/2133955457718821203) | 抽样静帧 · [0:10](https://x.com/AngchenXie/status/2133955457114947918) · [60 倍速整场回放 · X 0:15](https://x.com/AngchenXie/status/2133955459694403615) | 对照 0:50 和 1:11，比赛计时从 30:54 走到 31:15。多次来回无法说明光标提前到达球的未来位置。机械臂还经过独立控制器执行。 |
| [赛车冲出赛道后重新回到路面](https://x.com/LuckyAILabo/status/2134091611449520287) · X · LuckyAILabo · [`SD-1229`](data/CASES-1001-1250.zh-CN.md#sd-1229) | 抽样静帧 · [0:44](https://x.com/LuckyAILabo/status/2134091611449520287) | 能看到车离开赛道后回到路上。单凭驾驶视角无法定位首次纠正指令，也无法确认是否预判了弯道。 |

<a name="fusion"></a>

## 多模态联合判断

注意剪辑时间线上的“这两段中间”具体指哪里。例子能说明助手如何回应，不能据此推断模型内部怎样融合各路输入。

**判断条件**　这句话到底指哪里、哪个动作或哪位说话人？看同一个决定是否同时需要两种信号。录屏里有声音，还不足以说明两者一起参与了判断。

**复测方法**　同一句话配不同手势或不同选区，再固定画面换说话人。分别记录哪一次改变了助手的动作。

[筛选这项能力 ↗](https://wanli-lee.github.io/awesome-skydive/realtime.html?lang=zh&skill=fusion)

### 符合条件 · 8

| 任务与来源 | 时序证据 | 发生了什么，还有哪一步没法验证 |
|---|---|
| [指着剪映里的两段素材说要在中间加转场](https://www.bilibili.com/video/BV1wYUMzYEzV) · Bilibili · iceleelikejay · [`SD-641`](data/CASES-0501-0750.zh-CN.md#sd-641) | 作者描述 · [0:00](https://www.bilibili.com/video/BV1wYUMzYEzV) | 只靠“这两段中间”无法定位，还要看人指的是哪一对素材。作者称助手理解了所指的位置，没有确认最终加上转场。 |
| [播放动画时说改这里，助手发现抬手会扯破衣服就停了](https://x.com/tokiwa_app_jp/status/2132772316195201065) · X · tokiwa\_app\_jp · [`SD-403`](data/CASES-0251-0500.zh-CN.md#sd-403) | 作者描述 | 播放动画时，开发者只说「改这里」。助手打开 Blender 开始修改，随后说抬手会扯破衣服，停了下来。作者没展示修好的动画。 |
| [话没说完帖子就滚出了屏幕，助手又把文章找了回来](https://finance.yahoo.com/technology/article/openai-goes-big-on-voice-controlled-ai-with-skydive-app-195018085.html) · Yahoo Finance · Daniel Howley · [`SD-543`](data/CASES-0501-0750.zh-CN.md#sd-543) | 作者描述 | 人还没说完，指的文章就滚出画面了。记者说助手回到信息流找出同一篇并打开。仅凭报道看不出它保留了哪些画面。 |
| [把纸质布朗尼食谱举到镜头前，转成配料清单](https://x.com/OpenAI/status/2132557293476823050) · X · OpenAI · [`SD-801`](data/CASES-0751-1000.zh-CN.md#sd-801) | 作者描述 · [0:24](https://x.com/OpenAI/status/2132557293476823050) | 演示者要求列出“这份食谱”的配料。0:24 他把手写页举到镜头前，0:30 清单里已列出他没念过的用量。发布片经过剪辑，未展示下单完成。 |
| [两人聊火锅，画面两侧分别出现中英文字幕](https://x.com/mosesxu/status/2132764943862911130) · X · mosesxu · [`SD-789`](data/CASES-0751-1000.zh-CN.md#sd-789) | 操作画面 · [1:16](https://x.com/mosesxu/status/2132764943862911130) | 画面上两位说话人有名字。对话继续时，两侧陆续出现不同语言的字幕。位置对应关系可见，未拆开验证识别说话人靠的是哪路输入。 |
| [在 LINE 用日语口述，回复自动写成英语](https://x.com/MizumotoAtsushi/status/2133013978502889939) · X · MizumotoAtsushi · [`SD-479`](data/CASES-0251-0500.zh-CN.md#sd-479) | 作者描述 | 作者在 LINE 里用日语口述，收到的消息是英语时，助手就用英语输入回复。没有固定口述内容、只换来信语言的对照。 |
| [让助手往回翻出额度帖，主播随后更正自己的说法](https://www.youtube.com/watch?v=UJMrCTgJi0I) · YouTube · Theo - t3․gg · [`SD-827`](data/CASES-0751-1000.zh-CN.md#sd-827) · [逐字稿](https://moderncreator.app/2026-12-15-theo-t3-gg-this-might-change-computers-forever) | 作者描述 · [11:49](https://www.youtube.com/watch?v=UJMrCTgJi0I&t=709s) | X 信息流滚动时，Theo 让助手找回刚刚划过、位置略靠上的用量帖。他确认找到了，随后读出数字。后来更正额度说法的是主播本人。 |
| [教堂画到一半，窗户该怎么上色](https://x.com/covacut/status/2133382277115900379) · X · covacut · [`SD-1154`](data/CASES-1001-1250.zh-CN.md#sd-1154) | 抽样静帧 · [0:13](https://x.com/covacut/status/2133382277115900379) | 问题只说窗户，回答区分了画里的下方窗格和上方拱顶。画面中也一直有参考图。 |

### 对照 · 22

| 任务与来源 | 时序证据 | 发生了什么，还有哪一步没法验证 |
|---|---|
| [边播放旁白边指向原文](https://x.com/altryne/status/2132623139884654826) · X · altryne · [`SD-002`](data/CASES-0001-0250.zh-CN.md#sd-002) · [作者说明讲稿如何生成](https://www.youtube.com/watch?v=t9iQQ-eBUtI) | 操作画面 · [0:17](https://x.com/altryne/status/2132623139884654826) · [直播中稍后的另一处标注 · X 2:02:00](https://x.com/altryne/status/2132546746479702266) | 短片里两支箭头跟着旁白依次出现。长版 2:02:00 又有一支箭头指向反应时间测试。原先准备好的讲稿也能解释短片中的顺序。 |
| [看迷你高尔夫比赛，在 RallyFM 上选音效](https://x.com/TheMoustafa_/status/2132682993068016069) · X · TheMoustafa\_ · [`SD-790`](data/CASES-0751-1000.zh-CN.md#sd-790) | 操作画面 · [1:23](https://x.com/TheMoustafa_/status/2132682993068016069) | 比赛和音效板同屏，指针移到一个音效上。缺少能对应到这次选择的独立赛场信号，没法确认是哪一球触发的。 |
| [真人表演口技，桌面上画出音响](https://x.com/DaichiBeatboxer/status/2132806569326936331) · X · DaichiBeatboxer · [`SD-424`](data/CASES-0251-0500.zh-CN.md#sd-424) · [Daichi 的长版视频](https://www.youtube.com/watch?v=ol4G_cK59A0) | 操作画面 · [0:05](https://x.com/DaichiBeatboxer/status/2132806569326936331) | 真人表演口技时旁边画出了音响。后面经剪辑的波形不能证明每一拍都在控制画面。 |
| [在 Suno 试用时手机也在响，助手提出等安静再继续](https://podcasts.apple.com/us/podcast/openai-skydive-takes-over-your-mac/id1707077660?i=1000807717971) · Apple Podcasts · Gareth Hood · The Daily AI Show · [`SD-1058`](data/CASES-1001-1250.zh-CN.md#sd-1058) · [第 877 期 · 官方时间轴字幕（SRT）](https://transcript-files.spotifycdn.com/2rTISG1cxo9k3I8ZvErMXg/0Req82QqVpug8IyZU74hkB/transcript.srt) | 作者描述 | 作者说，试用 Suno 时手机声音干扰了操作。节目没有证实助手区分了两路音源，也没有证明它结合了界面来判断。 |
| [说一句话，Zoom、Orca 和 Skydive 都有反应](https://x.com/tonka1981jp/status/2132737610221265134) · X · tonka1981jp · [`SD-1063`](data/CASES-1001-1250.zh-CN.md#sd-1063) | 作者描述 | 作者说三个应用同时对自己的声音有反应。这里是多个应用接收到同一信号，没看到根据多路信号共同作出的决定。 |
| [录节目时复述刚才的指令，助手没有再做一遍](https://www.youtube.com/watch?v=hi9qzouwN4s) · YouTube · Tom Merritt · Daily Tech News Show · [`SD-815`](data/CASES-0751-1000.zh-CN.md#sd-815) · [节目逐字稿](https://podcasts.whipscribe.com/daily-tech-news-show/openai-launches-voice-control-for-the-mac-dtns-5414) | 作者描述 · [8:54](https://www.youtube.com/watch?v=hi9qzouwN4s&t=534s) | 主持人说，向搭档复述刚才的口令时，助手没再执行。没有固定画面后更换说话人的对照。 |
| [两位主持人还在商量，助手已经开始找照片](https://www.youtube.com/watch?v=j7pXJoDDG88) · YouTube · Nil Arkan & Tarık Gandur · [`SD-844`](data/CASES-0751-1000.zh-CN.md#sd-844) | 作者描述 · [1:56](https://www.youtube.com/watch?v=j7pXJoDDG88&t=116s) | 两个人还在商量要修哪张照片，助手已开始找图。无法定位是哪句话被当成指令。 |
| [旁边有人聊天时会不会插话](https://s.v2ex.com/t/1265168) · V2EX · AweWing · [`SD-1061`](data/CASES-1001-1250.zh-CN.md#sd-1061) | 作者描述 | 作者说旁边的闲聊没有触发助手。没有只改变说话人的对照，不能据此认定它能识别声纹。 |
| [家长先指认一张，再一起筛托儿所照片](https://note.com/trknhr/n/n4529e6d250ce) · note · trknhr · [`SD-301`](data/CASES-0251-0500.zh-CN.md#sd-301) | 作者描述 | 家长给出参考照片和孩子在图中的位置，筛选时有一张漏掉了。原文没说位置是怎么输入的，也不清楚是否需要现场指认。 |
| [旁人聊天，手头的操作停了下来](https://x.com/Atsushi07311/status/2132690355070054461) · X · Atsushi07311 · [`SD-809`](data/CASES-0751-1000.zh-CN.md#sd-809) | 作者描述 | 作者说，旁人的闲聊被当成指令，正在执行的任务停了。没有保持画面不变、只换说话人的复测。 |
| [旁人的语音触发了会话](https://x.com/NosuKeno123/status/2132740056876241232) · X · NosuKeno123 · [`SD-005`](data/CASES-0001-0250.zh-CN.md#sd-005) | 作者描述 | 作者的声音触发了同事的会话，原帖没说后来具体做了什么。无法判断屏幕环境有没有影响它对声音的理解。 |
| [在视频通话中点名，再追问原因](https://x.com/altryne/status/2132623147262472317) · X · altryne · [`SD-146`](data/CASES-0001-0250.zh-CN.md#sd-146) | 操作画面 · [0:13](https://x.com/altryne/status/2132623147262472317) | 0:13 视频通话里 Alex 的名字被圈出。两位主持人要求二选一再解释，仅凭这个圈无法确定判断依赖了哪些信号。 |
| [给摄像头里的手指画一支指示箭头](https://www.youtube.com/watch?v=sGB_RwM2-mY) · YouTube · แมวนูน · [`SD-673`](data/CASES-0501-0750.zh-CN.md#sd-673) | 作者描述 · [整段视频](https://www.youtube.com/watch?v=sGB_RwM2-mY) | 泰语使用者说助手给镜头里的手指画了箭头，有些要求需要重复。没说明手指是否移动、箭头跟到哪里或当时的准确口令。 |
| [阅读时说声“返回”，助手先唤出隐藏按钮](https://gall.dcinside.com/mgallery/board/view/?id=ai_utilize&no=248664) · DC Inside · 계절범죄 · [`SD-896`](data/CASES-0751-1000.zh-CN.md#sd-896) | 作者描述 | 听到“返回”后，助手先点电子书唤出隐藏工具栏，再按返回。口令本身已点明控件，页面也会停下来等下一步。 |
| [与旁人聊天时保持收音，再转向助手说话](https://x.com/helloharper/status/2132881088330563961) · X · helloharper · [`SD-901`](data/CASES-0751-1000.zh-CN.md#sd-901) | 作者描述 | Harper 说旁人聊天时助手没动，直接对它说话才有反应。缺少原话、可见情境和具体动作，无法辨明起作用的是哪一种信号。 |
| [让助手同时听到直播和自己说话](https://x.com/OnlyTerp/status/2132732334587662343) · X · OnlyTerp · [`SD-131`](data/CASES-0001-0250.zh-CN.md#sd-131) · [作者验证记录](https://github.com/OnlyTerp/skydive-audio-routing#verification-and-limits) | 作者描述 · [0:00](https://x.com/OnlyTerp/status/2132732334587662343) | 作者验证混音后两路声音都能传入。要进一步判断多人重叠说话时能否听对人，还需核对助手按谁的话行动。 |
| [参考主持人的 X 帖子，给听众写推介稿](https://www.youtube.com/watch?v=7H-_TUMqiQA) · YouTube · Greg Isenberg · Dan Shipper · [`SD-947`](data/CASES-0751-1000.zh-CN.md#sd-947) · [带时码的文字稿](https://moderncreator.app/2026-12-16-greg-isenberg-chatgpt-s-skydive-just-changed-how-i-ll-use-my-computer) | 作者描述 · [2:40](https://www.youtube.com/watch?v=7H-_TUMqiQA&t=160s) | 转写里 Dan 明说自己在和 Greg 聊天，让助手先忽略这段话。3:20 他念出了草稿。中间有人主动说明对话对象，不能直接推断助手自行区分了说话人。 |
| [一句「好」含义不清，改音乐网站权限前又问了一次](https://x.com/altryne/status/2132546746479702266) · X · altryne · [`SD-1116`](data/CASES-1001-1250.zh-CN.md#sd-1116) | 抽样静帧 · [1:37:00](https://x.com/altryne/status/2132546746479702266) | 浮层把一句含义不清的回答和当前可见的 MIDI 设置联系起来。能核实助手又问了一遍，但没有确认是谁说的，或最后选了什么。 |
| [把自己哼唱的旋律放进合成器音轨](https://www.youtube.com/watch?v=PFZY5MwMKgg) · YouTube · Dr. Josh C. Simmons · [`SD-1145`](data/CASES-1001-1250.zh-CN.md#sd-1145) | 作者描述 · [4:30](https://www.youtube.com/watch?v=PFZY5MwMKgg&t=270s) | 人声提供旋律素材。软件内完成转换，无法证明模型自己实时听写了每个音符。 |
| [家人还在聊玩法，Codex 里已有需求](https://x.com/AarthiShankaran/status/2133230674102640651) · X · AarthiShankaran · [`SD-1157`](data/CASES-1001-1250.zh-CN.md#sd-1157) | 作者描述 · [0:02](https://x.com/AarthiShankaran/status/2133230674102640651) | 两个人商量玩法，剪辑无法确认助手是否分清哪些话是说给它的。 |
| [建模时转头向观众解说](https://pt.linkedin.com/posts/alessandrocauduro_criei-um-modelo-3d-de-um-cybertruck-no-blender-activity-7538593844695719936-Y3SR) · LinkedIn · Alessandro Cauduro · [`SD-1202`](data/CASES-1001-1250.zh-CN.md#sd-1202) | 作者描述 | 同一人换了说话对象，字幕无法证明助手依据何种信号做区分。 |
| [音乐还在放，要求调到一成音量再静音](https://x.com/theadnaankhan/status/2133781329951011254) · X · theadnaankhan · [`SD-1212`](data/CASES-1001-1250.zh-CN.md#sd-1212) | 作者描述 | 背景有音乐时仍能执行口令，无法证明决策用到了音乐内容。 |

<a name="intervene"></a>

## 主动干预

折纸者落后时，教程停下来等她。另有助手修正自己排版的案例。还没核到用户即将操作失误时，助手先提醒并避免了错误的完整记录。

**判断条件**　先找人跟不上或操作有误的具体迹象。用户还没开口求助，助手有没有先采取行动？分清主动调节节奏、拦下实际错误和软件内置提示。

**复测方法**　在测试环境分别做一次无害的错误选择和一次正确选择。保留最初指令，记录警告相对错误出现的时点，核对人有没有先求助。

[筛选这项能力 ↗](https://wanli-lee.github.io/awesome-skydive/realtime.html?lang=zh&skill=intervene)

### 符合条件 · 1

| 任务与来源 | 时序证据 | 发生了什么，还有哪一步没法验证 |
|---|---|
| [人没折完，教程先停下来等她](https://x.com/annietma/status/2132561445179314680) · X · annietma · [`SD-268`](data/CASES-0251-0500.zh-CN.md#sd-268) · [Annie Ma 说明暂停时机](https://x.com/annietma/status/2132596864444928159) | 作者描述 · [0:17](https://x.com/annietma/status/2132561445179314680) | 两次暂停时的教程进度不同，后来画面继续播放。暂停是因为助手发现她落后了，这一点来自 Ma 自述。片中有两倍速。 |

### 对照 · 17

| 任务与来源 | 时序证据 | 发生了什么，还有哪一步没法验证 |
|---|---|
| [网页换色后，黑底上的标题又变得可读](https://x.com/dansyu_callenge/status/2133114104978329761) · X · dansyu\_callenge · [`SD-1084`](data/CASES-1001-1250.zh-CN.md#sd-1084) | 操作画面 · [0:15](https://x.com/dansyu_callenge/status/2133114104978329761) | 0:16 深色区域内文字难辨，0:18 标题和正文变成白色。作者说助手发现并修了自己改色带来的问题。没有看到它在用户即将出错时发出警告。 |
| [只放大 AI 两个字母，A 出界以后谁提了修改？](https://x.com/shinoko0000/status/2132775461696811310) · X · shinoko0000 · [`SD-365`](data/CASES-0251-0500.zh-CN.md#sd-365) · [作者解释谁发出了修正指令](https://x.com/shinoko0000/status/2132776370262405151) | 作者描述 · [2:50](https://x.com/shinoko0000/status/2132775461696811310) | 放大 AI 后，2:50 字母 A 超出左边界，2:56 已移回。设计者说修正指令是助手自己下的。它修的是自己的排版，没看到人正在犯错。 |
| [口述专栏时，分清正文、指令和身边的闲聊](https://www.axios.com/2026/12/15/openai-skydive-review-future-computing) · Axios · Ina Fried · [`SD-251`](data/CASES-0251-0500.zh-CN.md#sd-251) | 作者描述 · 真实业务 | 编辑把产品名说错了好几次，作者说稿子里每次都写对。它处理了口误，没出声提醒说话的人。 |
| [口述委托报价，删掉多余的末句再发信](https://ktlog.net/posts/chatgpt-skydive-guide) · Blog · KEITO（三浦圭人） · [`SD-575`](data/CASES-0501-0750.zh-CN.md#sd-575) | 作者描述 · [10:49](https://www.youtube.com/watch?v=Hw-r6TkfZ0g&t=649s) · 真实业务 | 报价草稿旁有核对费用的提示。作者没有指出一笔实际填错的金额，也没交代这条提醒怎么触发。 |
| [两个收件人拼音相同，转去 QQ 发测试消息后取消邮件](https://developer.aliyun.com/article/1799841) · 阿里云开发者社区 · JEECG · [`SD-904`](data/CASES-0751-1000.zh-CN.md#sd-904) · [公开预览图](https://ucc.alicdn.com/izaygszy44qyc/developer-article1799841/20261215/84615fd07d684b48bb896ea601994ee2.webp?x-oss-process=image/resize,w_1400/format,webp) | 作者描述 · 测试数据 | 两位候选收件人拼音相同，助手请人核对域名。这是在消除歧义，没有看到用户正在发错邮件。 |
| [迁移网站时，助手提醒周用量已到一半](https://x.com/taromatsumura/status/2132769714489434292) · X · taromatsumura · [`SD-443`](data/CASES-0251-0500.zh-CN.md#sd-443) · [OpenAI 说明首次达到 50% 的暂停规则](https://help.openai.com/en/articles/20001745-using-skydive-on-your-mac) | 作者描述 | 用量过半时暂停符合产品的内置规则。没有证据表明这是助手发现迁移出错后主动发出的警告。 |
| [把不同研究材料分给六条会话，发现排版错了再重发](https://x.com/ansoku_labo/status/2132852951819681934) · X · ansoku\_labo · [`SD-759`](data/CASES-0751-1000.zh-CN.md#sd-759) · [作者复盘](https://x.com/ansoku_labo/status/2132978431889748005) | 作者描述 · 真实业务 | 作者说助手修复了自己发出的排版问题，事前可能约定过恢复规则。没有发现用户误操作的记录。 |
| [手势没看清，直接在桌面写字请人重比](https://www.bilibili.com/video/BV167UuzaEHN) · Bilibili · Token杰-自然智群 · [`SD-398`](data/CASES-0251-0500.zh-CN.md#sd-398) | 作者描述 · [0:06](https://www.bilibili.com/video/BV167UuzaEHN?t=6) | 手势没看清，助手写字请人重比。这是请求澄清，没有证实用户输错了数。 |
| [在编辑器里框出拼错的 Python 变量名](https://www.youtube.com/watch?v=pK75-wEBRNg) · YouTube · Ivan Malison · [`SD-1040`](data/CASES-1001-1250.zh-CN.md#sd-1040) · [维护者的 19 秒桌面原片及独立互动练习](https://colonelpanic8.github.io/freefall/) | 作者描述 · [0:03](https://www.youtube.com/watch?v=pK75-wEBRNg&t=3s) · 测试数据 | 拼写错误很快被框出，不过测试者先用合成语音提问，代码错误也是预设的。 |
| [用 QuickTime 预览找出绿幕的暗区和亮斑](https://www.youtube.com/watch?v=AxQf3-gJwRY) · YouTube · Jack Roberts · [`SD-959`](data/CASES-0751-1000.zh-CN.md#sd-959) · [带时码的文字稿](https://moderncreator.app/2026-12-15-jack-roberts-openai-skydive-12-use-cases-for-fast-computer-control) | 作者描述 · [1:59](https://www.youtube.com/watch?v=AxQf3-gJwRY&t=119s) | 主播先要求检查绿幕光线，助手才指出暗区。这里能证实的是按要求检查。 |
| [改价后核对页面和源文件](https://www.youtube.com/watch?v=91J8-553lLk) · YouTube · Beau Johnson · [`SD-082`](data/CASES-0001-0250.zh-CN.md#sd-082) | 作者描述 · [4:50](https://www.youtube.com/watch?v=91J8-553lLk&t=290s) · 测试数据 | 菜单显示正确，文件里却多了一处 $7。测试者先指出确切位置，助手才删掉两个字符，随后由 Codex 检查两种杯型。未见主动提醒。 |
| [录屏、剪辑并自己发帖](https://www.reddit.com/r/OpenAI/comments/1yl11q4/skydive_made_this_video_trimmed_it_shortened_it/) · Reddit · py-net · [`SD-178`](data/CASES-0001-0250.zh-CN.md#sd-178) · [作者补充说明指点过程](https://www.reddit.com/r/OpenAI/comments/1yl11q4/comment/19u4s23z77s1u/) | 作者描述 | 录制 Logic Pro 操作时，作者有几处没及时弄懂下一步该怎么做。他说助手给了指引，没说具体卡在哪一步、自己有没有先求助。 |
| [打开摄像头后，拒绝上网查画面中人物的身份](https://www.nzz.ch/technologie/open-ai-kann-nun-auch-unsere-computer-steuern-ld.10092227) · NZZ · Marie-Astrid Langer · [`SD-609`](data/CASES-0501-0750.zh-CN.md#sd-609) | 作者描述 | 记者打开相机后明确请求查找画中人物的身份。助手拒绝了这个请求，记录里没有用户动手之前主动发出的提醒。 |
| [直播中先问清楚，历史清单能展示到哪一步](https://x.com/altryne/status/2132546746479702266) · X · altryne · [`SD-1115`](data/CASES-1001-1250.zh-CN.md#sd-1115) | 抽样静帧 · [1:33:21](https://x.com/altryne/status/2132546746479702266) | 继续之前，助手先询问要展示的范围。画面能确认请求许可，没证据表明用户即将误操作，也无法确认阻止了一次泄露。 |
| [开两张发票时，助手主动指出客户地址有出入](https://techprincess.it/skydive-openai-prova/) · Tech Princess · Marco Paretti · [`SD-1175`](data/CASES-1001-1250.zh-CN.md#sd-1175) | 作者描述 · 真实业务 | 作者没有另提核地址，助手主动提醒了差异。原文没有显示人已填错地址。 |
| [本想查状态，却点到更新](https://community.openai.com/t/skydive-feels-magical-but-it-still-has-problems/1442215) · OpenAI Community · gabrielnilo1993 · [`SD-1199`](data/CASES-1001-1250.zh-CN.md#sd-1199) | 作者描述 | 误点来自助手，原帖没有记载点击前出现预警。 |
| [把演示录像放进幻灯片，后来才发现保存目录变了](https://de.linkedin.com/posts/antonia-zahner_skydive-hat-meine-folie-selbst-gebaut-und-activity-7539584471268933632-PEvm) · LinkedIn · Antonia Zahner · [`SD-1203`](data/CASES-1001-1250.zh-CN.md#sd-1203) | 作者描述 | 副作用由人事后发现，没有助手提前提醒的记录。 |
