# china-calendar

中国日历订阅源，数据来自 [YangH9/ChinaCalendar](https://github.com/YangH9/ChinaCalendar)（MIT），
去掉了「数九」条目（内容本身不想要），其余全部保留：法定节假日与调休补班、节日纪念日、二十四节气。

- 订阅地址：https://ll8194.github.io/china-calendar/calendar.ics
- 更新：每天 03:00（Asia/Shanghai）抓取上游并重建，节假日安排变化会自动跟上。
- 生成规则见 `filter.py`：删除 SUMMARY 匹配 `『[冬夏][一二三四五六七八九]九』` 的整个事件块，其余原样保留。

## 使用

Google 日历网页端：其他日历 → 通过网址添加 → 粘贴上面的地址。
Android 的 Google 日历 App 不会自动显示网页端加的日历，需在「设置 → 同步日历」里打开。

## 许可

日历数据来自 YangH9/ChinaCalendar，遵循其 MIT 许可证；本仓库只做过滤，不含个人数据。
