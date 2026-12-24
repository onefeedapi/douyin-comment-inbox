# 抖音评论增量导出 · OneFeedAPI

评论翻页按请求分别结算。失败的请求不扣费，已成功的页面仍独立计费。成功返回空列表可能产生费用。重试前先核对请求号和[价目表](https://onefeedapi.com/zh/pricing/)。

Failed requests are free. Previously successful pages are billed individually, including empty pages where applicable. Check the request ID and [pricing](https://onefeedapi.com/pricing/) before retrying.

[English](README.en.md) · [API](https://onefeedapi.com/zh/apis/douyin/videos/comments/list/?utm_source=github&utm_medium=readme&utm_campaign=douyin-comment-inbox) · [Pricing](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=readme&utm_campaign=douyin-comment-inbox) · [API Key](https://onefeedapi.com/console/?utm_source=github&utm_medium=readme&utm_campaign=douyin-comment-inbox&capability=douyin.videos.comments.list)

同一句“哪里买”可能由多人提出。样例保留两条不同编号的同文咨询，但重复页只计一次。表格以文本导入 ID 列，保留长编号。

<!-- task-install -->

## 售后追问是否已解决 · Audit a support thread

[查看技能说明 · Review instructions](https://github.com/onefeedapi/skills/tree/main/douyin-support-thread)

```sh
npx skills add onefeedapi/skills --skill douyin-support-thread
```

只看导出的对话。用户问能否换货及运费谁承担，店铺仅回复可以换货。把运费单列为未答，隐藏昵称。

A customer asks about exchanges and shipping costs. The shop confirms exchanges only. Record the unanswered shipping question without exposing the customer name.

<!-- /task-install -->

## 离线演示

需要 Python 3.9 或更高版本。安装后默认读取本地模拟数据。把同一份结果合并两次，new.csv 应只有表头。

```sh
python3 -m pip install git+https://github.com/onefeedapi/douyin-comment-inbox.git
douyin-comment-inbox
sample="$HOME/.onefeedapi-examples/douyin-comment-inbox/demo/results.csv"
douyin-comment-inbox --merge "$sample" "$sample" --out merged-demo
```

## 真实查询需要单独授权

把 视频数字 ID / numeric video ID 替换为真实公开标识。通过环境变量 ONEFEED_API_KEY 提供密钥。以下命令最多请求一页，空页也可能计费。

```sh
echo '{"id":"视频数字 ID / numeric video ID"}' > source.json
douyin-comment-inbox --live --input source.json --steps 1 --budget 0.002 --run snapshot01
```

预算以美元计，涵盖同一运行累计预留。继续翻页时沿用原运行名并按需提高总预算。游标过期或费用不明时先检查账单。同一来源的新快照用新运行名，合并时先旧后新，输出到不存在的目录。缺失条目不会被推断为删除。只处理有权访问的公开数据。
