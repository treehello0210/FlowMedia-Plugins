# FlowMedia 自动化插件

**最低版本为 FlowMedia Docker 1.0.95。** 这里列出 MoviePilot 全市场累计安装次数前 20 名的插件及其 FlowMedia 对应实现。第 14、17 名跳过，共提供 18 个安装包。下表链接可查看各版本的安装包和清单。

## 安装与首次执行

1. 在「插件管理 → 配置」填写 `treehello0210/FlowMedia-Plugins`，保存后进入「插件市场」刷新。
2. 选择插件并安装。新装插件默认停用。先保存配置，再启用并点击「开始执行」。Cron 按北京时间执行，清空后只支持手动运行。
3. 在系统通知、对应业务历史或插件详情中核对结果。自动转种和 IYUU 自动辅种有独立任务面板。
4. 若看不到新插件，确认容器已更新且市场刷新成功。新包与宿主支持的版本及 SHA-256 绑定，改写清单或替换 ZIP 将无法安装。

所有业务动作由 FlowMedia 宿主执行。插件工作容器不直接访问网络、主程序数据库或媒体目录。涉及外部服务的功能需要相应的账号或接口配置和可用网络。支持预览的插件建议先预览，确认范围后再启用自动写入。

## 安装量与功能对照

2026 年 12 月 12 日 13:52:36（北京时间）读取 [MoviePilot 安装统计接口](https://movie-pilot.org/plugin/statistic)，按插件 ID 汇总的累计安装次数降序排列。数值来自用户自愿共享的安装数据，包含第三方仓库，不代表独立用户数或 GitHub 发行包的下载次数。统计方式见 [MoviePilot 统计实现](https://github.com/jxxghp/MoviePilot/blob/main/app/helper/plugin.py)。功能参考 [官方插件库](https://github.com/jxxghp/MoviePilot-Plugins)、[第三方目录监控](https://github.com/thsrite/MoviePilot-Plugins/blob/main/package.v3.json) 和 [订阅提醒与更新管理](https://github.com/thsrite/MoviePilot-Plugins/blob/main/package.json)。

| 排名 | MoviePilot 插件 | 安装次数 | FlowMedia 安装包 | 功能与适用范围 |
| ---: | --- | ---: | --- | --- |
| 1 | AutoSignIn | 2,423,646 | [站点自动签到 1.0.0](../plugins/site_signin/1.0.0/) | 批量执行已配置站点的签到，复用每日成功记录，跳过已完成站点。 |
| 2 | SiteStatistic | 1,907,925 | [站点数据统计 1.0.0](../plugins/site_statistics/1.0.0/) | 按站点汇总上传、下载、分享率、做种数和体积，在通知中列出相邻采集的流量增量。 |
| 3 | BrushFlow | 1,406,391 | [站点刷流 1.0.0](../plugins/site_traffic/1.0.0/) | 按促销标签、体积、下载人数筛选资源，预览或向默认下载器提交，限制每日和单批用量。 |
| 4 | LibraryScraper | 1,217,151 | [媒体库刮削 1.0.0](../plugins/library_scraper/1.0.0/) | 对系统选定的媒体库执行本地元数据与图片检查，对缺失或不完整的条目重新刮削。 |
| 5 | TorrentTransfer | 1,172,062 | [自动转种 1.1.1](../plugins/auto_transfer/1.1.1/) | 在 qBittorrent 与 Transmission 间转移做种任务，支持路径映射、标签及体积上下限。 |
| 6 | CloudLinkMonitor | 897,121 | [云盘目录监控 1.0.0](../plugins/cloud_link_monitor/1.0.0/) | 定时检查已挂载目录变化，调用已配置的增量归档或链接同步任务。 |
| 7 | IYUUAutoSeed | 807,247 | [IYUU 自动辅种 1.0.0](../plugins/iyuu_reseed/1.0.0/) | 从下载器收集做种哈希，查询 IYUU，匹配已启用站点的候选并核验目标哈希和分片。 |
| 8 | SubscribeReminder | 804,864 | [订阅提醒 1.0.0](../plugins/subscribe_reminder/1.0.0/) | 按订阅日历列出当天上映、剧集和音乐发行信息，自动合并相同日程，支持手动重发。 |
| 9 | PluginAutoUpdate | 735,051 | [插件更新管理 1.0.0](../plugins/plugin_auto_update/1.0.0/) | 检查已安装的官方插件，默认报告更新，可按插件 ID 开启自动更新。 |
| 10 | MediaServerRefresh | 683,235 | [媒体库服务器刷新 1.0.0](../plugins/media_refresh/1.0.0/) | 归档或链接同步有新成功记录时自动刷新指定 Emby 实例，失败的实例下次单独重试。 |
| 11 | SystemNotification | 641,296 | [系统通知汇总 1.0.0](../plugins/system_notification/1.0.0/) | 按级别和标题关键字汇总新增系统通知，首次执行仅记录起点。仅推送分类及数量，详情请查看通知中心。 |
| 12 | PersonMeta | 594,389 | [演职人员刮削 1.0.0](../plugins/person_meta/1.0.0/) | 从最近入库影片中按 TMDB 人员 ID 补齐中文名及缺失头像，跳过已锁定的资料。默认仅预览。 |
| 13 | DoubanSync | 568,461 | [豆瓣想看 1.0.0](../plugins/douban_sync/1.0.0/) | 同步公开的豆瓣想看动态。默认仅预览，启用自动添加后按系统设置执行首次搜索。 |
| 14 | SyncCookieCloud | 555,390 | 跳过 | 本次未提供对应安装包。 |
| 15 | EmbyMetaRefresh | 537,863 | [Emby 元数据刷新 1.0.0](../plugins/emby_meta_refresh/1.0.0/) | 按实例、入库时间、媒体类型和路径逐项刷新，可同时补齐演职人员中文名。默认仅预览缺失项。 |
| 16 | RemoveLink | 525,687 | [清理失效归档链接 1.0.0](../plugins/remove_link/1.0.0/) | 按本地归档历史核对硬链接和软链接。先建立基线，源文件消失后先预览，确认后移至同目录的隐藏隔离区，可按记录 ID 手动恢复。 |
| 17 | IyuuAuth | 508,136 | 跳过 | 本次未提供对应安装包。 |
| 18 | MoviePilotUpdateNotify | 444,912 | [FlowMedia 更新提醒 1.0.0](../plugins/flowmedia_update_notify/1.0.0/) | 检查当前镜像和 Docker Hub 稳定版本，发现新版本时发送提醒，定时执行不重复提醒同一版本。 |
| 19 | PopularSubscribe | 431,959 | [热门媒体订阅 1.0.0](../plugins/popular_subscribe/1.0.0/) | 按类型和评分筛选 TMDB 热门榜。默认仅预览，启用自动添加后按系统设置执行首次搜索。 |
| 20 | AutoBackup | 430,639 | [自动备份 1.0.0](../plugins/auto_backup/1.0.0/) | 加密备份到配置目录下的 auto_backup。SQLite 保存完整数据库，PostgreSQL 仅保存应用配置。请单独妥善保管配置目录下的 .auto-backup.key。 |

## 前十项插件的配置与运行边界

- **站点自动签到** 支持多个站点名称或 ID，用逗号分隔。留空使用系统已选的自动签到站点。需验证码的站点按站点要求手动完成，结果见签到历史。
- **站点数据统计** 读取已保存的站点数据，实际更新速度取决于站点刷新周期。留空汇总全部启用站点。首次采集建立基准，缺失读数不会被当成零或清空另一方向的基准。计数器回退时重新建立基准。
- **站点刷流** 必须指定站点，初始为手动预览。只筛选标有「免费」或「2X 免费」且体积已知的资源。启用自动提交前请确认站点规则、促销期限和下载目录可用空间。每日额度按站点标注体积预算，超时后暂留额度，避免重复提交。插件不会清理下载文件或删除任务。
- **媒体库刮削** 先在系统元数据设置中选择实例和分类，配置本地路径映射。完整条目跳过，检查不可用时不重写。对不完整条目，原有刮削服务会重建相应 NFO 和封面，请先用小范围任务核对效果。「任务已启动」表示已进入执行队列，最终结果见元数据历史。
- **自动转种** 见[转种配置说明](auto_transfer.md)。新装 1.1.1 默认保留源任务，并执行目标下载器校验。从旧版升级时沿用原有配置。手动升级后请复核校验选项并重新启用。启用暂停或移除源任务时，主程序先复核目标哈希与保存目录，无法确认则保留源任务。仅移除任务记录，不删除本地文件。
- **云盘目录监控** 填写任务名称或 ID，按所选类型匹配已启用任务。默认每五分钟增量检查，支持挂载目录与 CloudDrive2 文件系统任务。已在运行或暂停的任务会跳过。归档任务会沿用其转移模式，选择前请确认目标路径和移动规则。已有相同计划时避免重复调度。
- **IYUU 自动辅种** 需自行配置 IYUU 令牌、目标下载器和路径映射。执行时宿主会向 IYUU 报送可匹配站点的编号和下载器的做种哈希。只使用与已启用站点主机名一致的结果，借助本地已有的站点搜索授权取种，搜索不到或哈希不符的候选不会添加。默认先进入人工审核，目标下载器保留校验。令牌不传入插件工作容器。
- **订阅提醒** 可选全部、影视或音乐。未配置 TMDB 时，影视日程可能无法读取。提醒写入系统通知，并遵循已启用的外部通知渠道。相同日程在同一天只自动提醒一次。
- **插件更新管理** 只检查能在官方仓库核对现有包摘要的插件。自动更新仅对明确填写的 ID 生效，跳过自身、忙碌任务和跨主版本、作者或权限变化的包。更新时保留配置和启用状态，可通过插件管理回滚。私有市场不会被此插件访问。
- **媒体库服务器刷新** 使用 Emby 实例名称或 ID，留空使用全部实例。首次定时运行若已有成功记录会触发一次刷新。后续每五分钟合并检查一次，手动执行可直接触发全库扫描。刷新请求已提交不表示服务器扫描已经完成。已在归档任务中启用相同刷新动作时，可按需停用本插件。

## 第 11 至 20 名中可安装的插件

### 11. 系统通知汇总 `system_notification`

参考 [InfinityPacer 的 SystemNotification](https://github.com/InfinityPacer/MoviePilot-Plugins/blob/main/package.json#L1438-L1457)，上游把系统通知转发到已配置的通知渠道。

FlowMedia 默认每 15 分钟检查一次系统通知。首次执行记录起点，后续按标题关键字和通知级别筛选，可选全部、警告和错误、仅错误。只汇总新增条数、级别和固定分类，不发送原始标题、正文或站点凭据。点击右上角头像，选择「系统通知」查看详情。任务排除自身汇总，保持原有已读状态。历史最多保留 1,000 条，两次执行之间被清理的记录无法补发。

开启「发送结果通知」后，汇总与更新提醒复用系统通知总开关、允许发送的时间段和已配置渠道。时段外暂缓到下次执行，渠道接收情况以对应服务为准。关闭插件通知后仍可执行检查，系统通知汇总会继续推进读取位置。

### 12. 演职人员刮削 `person_meta`

[MoviePilot 官方插件目录](https://github.com/jxxghp/MoviePilot-Plugins/blob/main/package.json#L3143-L3169)将中文名和头像列为核心功能。FlowMedia 从选定 Emby 实例近期入库的媒体提取人员，按实例内的人员 ID 去重，使用 Emby 已绑定的 TMDB ID 查询[人物详情](https://developer.themoviedb.org/reference/person-details)。可设置天数、路径关键字、条目数和人数上限，姓名、头像可分开启用。默认只预览，不下载头像或写入。

开启写入后，优先采用中文名称，别名存在多种中文写法时保留原名。缺少可靠身份、人员被锁、已有中文名或已有主图时分别跳过。写入前再次读取人员资料并核对身份及编辑状态，保留其他返回字段。仅上传校验过的 JPEG 或 PNG 图片，最多 4 MiB，不删除旧头像。接口见 [Emby 条目更新](https://dev.emby.media/reference/RestAPI/ItemUpdateService.html)和[图片上传](https://dev.emby.media/reference/RestAPI/ImageService/postItemsByIdImagesByTypeByIndex.html)。

### 13. 豆瓣想看 `douban_sync`

默认每天 08:00 执行。可填写最多 8 个豆瓣用户 ID，读取公开的想看动态，按天数、电影或剧集筛选。默认预览最近 30 天的候选作品，单次上限默认 5 部。开启自动添加后，以豆瓣条目 ID 创建系统订阅，同时登记首次搜索。

参考 [MoviePilot 豆瓣想看的公开实现](https://github.com/jxxghp/MoviePilot-Plugins/blob/main/plugins.v2/doubansync/__init__.py#L531-L704)。FlowMedia 通过现有豆瓣详情服务核对条目 ID，不需要提供 Cookie，不按同名影片猜测 TMDB ID。每轮最多查询 80 个未处理条目的详情。天数设为 0 仅取消时间筛选，可见范围仍取决于豆瓣公开动态。首次搜索和后续下载遵循系统配置。

### 15. Emby 元数据刷新 `emby_meta_refresh`

[上游插件说明](https://github.com/thsrite/MoviePilot-Plugins/blob/main/package.json)涵盖最近入库、独立覆盖元数据及图片、剧集与单集处理和人员中文化。FlowMedia 复用系统 Emby 配置，按时间窗口、类型和路径筛选最近的电影、剧集、季或单集。默认只预览缺失简介、演职人员或主图的条目。可显式启用[逐条刷新](https://dev.emby.media/reference/RestAPI/ItemRefreshService/postItemsByIdRefresh.html)，关闭递归，两个覆盖开关默认关闭。可选的人名补全复用人员身份校验，不能和覆盖元数据同时启用。

定时执行保留最近 2,048 个成功提交的标记，跳过已提交项，失败项可重试。手动执行可以重新提交。统计代表 Emby 接收了请求，服务器后续刮削是否完成需查看 Emby 结果。两个媒体插件均限定在每个实例最近的指定条目和人数内，留空 Cron 时只手动执行。

### 16. 清理失效归档链接 `remove_link`

[MoviePilot 官方插件目录](https://github.com/jxxghp/MoviePilot-Plugins/blob/main/package.json#L3443-L3487)描述了源文件删除后连带处理相关硬链接的功能。FlowMedia 依据指定的已启用本地硬链接或软链接归档任务的成功记录，按手动或 Cron 周期核对。默认仅预览，不递归扫描任意目录，不删除源文件，也不清空隔离区。

1. 在源文件与目标链接都存在时执行，核实同一文件的设备号及 inode，记录路径与目录身份、挂载、文件指纹和链接数。没有基线的失效项不移动。
2. 源文件消失后先执行预览，通知列出待确认的归档记录 ID。目录缺失、挂载改变、任务忙碌、重复记录、链接数不符合预期、目标被替换或软链接指向不一致时跳过。
3. 选择「确认隔离」，可用归档记录 ID 限定范围，留空会处理本次检查范围内已预览的候选。每项在移动前再次核验，使用同盘、不可覆盖的原子重命名移至目标父目录的 `.flowmedia-quarantine/<归档记录 ID>-<标识>.fmq`。没有安全移动能力的文件系统不会退回普通覆盖操作。
4. 恢复时选择原任务，切换至「手动恢复」，填写对应记录 ID 并手动运行。仅在隔离文件身份仍然匹配、原位置为空时恢复原名。软链接的源文件仍需由用户另行恢复。完成后将操作切回「仅预览」。请保留原任务、归档记录和插件状态。更换挂载或清除状态导致自动核验失败时，可根据归档记录 ID 手工核实隔离区文件，确认原位置未占用后再恢复。

### 18. FlowMedia 更新提醒 `flowmedia_update_notify`

参考 [jxxghp 的 MoviePilotUpdateNotify](https://github.com/jxxghp/MoviePilot-Plugins/blob/main/package.v2.json)，上游提供版本发布提醒和自动重启选项。

FlowMedia 默认每天 09:00 用现有版本检查服务比较当前正式镜像和官方 Docker Hub 最新稳定版本。发现更高版本后列出当前版本、最新版本，并引导用户点击右上角头像，选择版本号查看更新步骤。定时运行对同一版本去重。手动运行可再次检查。无法核实本机版本或获取新版本时报告失败，过期缓存不会触发提醒。插件不会拉取镜像、升级或重启容器。

### 19. 热门媒体订阅 `popular_subscribe`

默认每天 09:00 执行。复用 FlowMedia 已配置的 TMDB 接口，支持日榜、周榜、最低评分和筛选后前 1 至 50 名。默认预览周榜前 10 名，每轮最多读取 5 页。动漫指带动画分类的剧集，其他剧集归入剧集，动画电影归入电影。

[MoviePilot 热门媒体订阅](https://github.com/thsrite/MoviePilot-Plugins/blob/main/plugins/popularsubscribe/__init__.py#L249-L379) 使用 MoviePilot 社区的订阅统计。FlowMedia 采用 TMDB 热门榜，名次不代表订阅人数，也无需共享订阅记录。

**两项订阅插件的去重规则**　「豆瓣想看」和「热门媒体订阅」都会跳过已有订阅，默认还会跳过已启用的内置媒体库中可用的同类作品。系统按来源 ID 或可比对的外部 ID 判断。若缺少共同标识，无法跨来源判重。每个插件分别保留最近 1,500 个成功添加的作品标识，预览和失败均不记入历史。自动添加后按系统配置执行首次搜索。

### 20. 自动备份 `auto_backup`

参考 [thsrite 的 AutoBackup](https://github.com/thsrite/MoviePilot-Plugins/blob/main/package.v2.json#L2347-L2382)，上游支持数据库、配置和自定义路径备份。

FlowMedia 默认每天 03:00 在持久化配置卷下的 `auto_backup/` 生成加密文件，每类保留 7 份，可调为 1 至 30 份。SQLite 使用在线备份接口保存整个数据库，含已提交的 WAL 数据，并执行快速一致性检查。外接 PostgreSQL 仅导出 `system_settings` 表中的应用配置，不含用户、媒体、任务等其他表。两种模式都不会额外收集媒体、环境文件、独立凭据或授权文件。数据库本身可能含有敏感信息，解密文件须按凭据保护。

每次备份使用独立的 12 字节随机数，压缩后以 AES-256-GCM 加密，写入临时文件并回读验证通过后才发布和轮替。默认目录为 `/app/config/auto_backup`，目录权限为 0700，归档和独立密钥 `/app/config/.auto-backup.key` 权限为 0600。插件不接受外部目标路径，也不会上传备份、密钥或数据库内容。成功通知只记录备份范围和校验结果。密钥丢失后无法解密历史备份，请单独离线保管密钥，并限制宿主机和文件管理器对配置卷的访问。配置卷损坏会影响卷内所有副本。

## 在隔离目录恢复备份

1. 选取所需的 `.fmb` 文件，连同原始的 `.auto-backup.key` 复制到只有管理员可访问的空目录中。保留原件。确保目标有足够空间容纳解密结果。
2. 在该目录将以下代码保存为 `restore.py`，使用装有 `cryptography` 的 Python 3.11 执行 `python restore.py 备份文件名.fmb`。脚本只创建新文件，不覆盖已有数据。校验失败时请检查原密钥和备份文件。

```python
import gzip, os, shutil, sqlite3, sys, tempfile
from pathlib import Path
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

os.umask(0o077)
key = Path(".auto-backup.key").read_bytes()
with Path(sys.argv[1]).open("rb") as src, tempfile.TemporaryDirectory(dir=".") as work:
    header = src.read(19)
    names = {b"FMBAK1S": "restored.db", b"FMBAK1P": "settings.json"}
    target = names[header[:7]]
    size = src.seek(-16, os.SEEK_END) - len(header)
    if size <= 0 or len(key) != 32:
        raise ValueError("备份文件或密钥无效")
    decrypt = Cipher(algorithms.AES(key), modes.GCM(header[7:], src.read(16))).decryptor()
    decrypt.authenticate_additional_data(header)
    src.seek(len(header))
    zipped = Path(work) / "data.gz"
    with zipped.open("xb") as tmp:
        while size:
            part = src.read(min(size, 262144))
            if not part:
                raise EOFError("备份文件不完整")
            tmp.write(decrypt.update(part))
            size -= len(part)
        tmp.write(decrypt.finalize())
    output = Path(work) / target
    with gzip.open(zipped, "rb") as data, output.open("xb") as dst:
        shutil.copyfileobj(data, dst)
    if target == "restored.db":
        db = sqlite3.connect(output)
        try:
            if db.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
                raise ValueError("数据库校验失败")
        finally:
            db.close()
    os.link(output, target)
    print(target)
```

### 恢复 SQLite 数据库

先停用连接该库的所有容器和进程，完整保留当前配置卷及 `flowmedia.db`、`flowmedia.db-wal` 和 `flowmedia.db-shm`（如有）。在隔离的配置卷副本中移走上述三项旧文件，将 `restored.db` 复制为 `flowmedia.db`，恢复原运行用户和文件权限。使用相同版本镜像核对配置和业务记录后再切换到该卷。遇到问题时停机并切回原配置卷。

### 恢复 PostgreSQL 应用配置

先备份现有数据库并在相同版本的数据库副本验证。下面的脚本使用 `asyncpg` 和标准 PostgreSQL 连接环境变量，须事先确认目标副本、数据库及账号，建议通过受保护的密码文件提供凭据。脚本在一个事务中按分类和键合并 `settings.json` 的配置，目标中其余配置和其他表保持不变。正式恢复前先停用应用，核对恢复结果后重启。完成后清理隔离目录内的密钥副本和明文。

```python
import asyncio, asyncpg, json
from pathlib import Path

async def restore():
    rows = json.loads(Path("settings.json").read_text(encoding="utf-8"))
    db = await asyncpg.connect()
    try:
        async with db.transaction():
            await db.executemany(
                "INSERT INTO system_settings(category,key,value) VALUES ($1,$2,$3) "
                "ON CONFLICT(category,key) DO UPDATE SET value=excluded.value",
                [(row["category"], row["key"], row["value"]) for row in rows],
            )
    finally:
        await db.close()

asyncio.run(restore())
```

## 新增插件的验证范围

- **媒体处理**　在临时数据库和目录中验证真实硬链接、相对软链接、隔离和恢复。使用模拟的 Emby 与 TMDB 响应检查预览、身份及锁定状态、图片格式、筛选、失败重试等行为。共 15 项测试通过。
- **订阅**　8 项离线测试通过，覆盖多用户重复想看、已看及过期作品、剧集与动漫分类、榜单分页、评分与数量限制、异常数据和跨站重定向。两项插件另在临时目录安装并通过宿主执行，分别预览 1 项、添加 1 项、再次执行跳过 1 项，临时库新增 2 条订阅和 2 条首次搜索记录。未连接真实账号或执行实际下载。
- **系统通知、更新和备份**　9 项隔离测试通过，覆盖通知起点、筛选脱敏、去重、允许发送时段、稳定版本比较和异常处理，以及 SQLite 在线快照、解密恢复、未提交事务隔离、损坏和密钥异常、权限、磁盘不足与保留份数。上面的解密脚本已分别恢复 SQLite 数据库和配置 JSON。在隔离的 PostgreSQL 实例中执行本插件并运行上述两段脚本，成功恢复修改项和缺失项，保留其他设置与测试业务表。未向实际渠道发送通知，未操作外部 PostgreSQL 实例。
