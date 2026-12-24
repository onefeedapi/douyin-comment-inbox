# Incremental Douyin comment export · OneFeedAPI

[中文](README.md) · [API](https://onefeedapi.com/apis/douyin/videos/comments/list/?utm_source=github&utm_medium=readme&utm_campaign=douyin-comment-inbox) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=readme&utm_campaign=douyin-comment-inbox) · [API Key](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=readme&utm_campaign=douyin-comment-inbox&capability=douyin.videos.comments.list)

Two readers can ask the same question. The sample keeps both purchase inquiries by ID and removes overlapping records. Import identifier columns as text to preserve long IDs.

<!-- task-install -->

## Audit a support thread

[Review instructions](https://github.com/onefeedapi/skills/tree/main/douyin-support-thread)

```sh
npx skills add onefeedapi/skills --skill douyin-support-thread
```

A customer asks about exchanges and shipping costs. The shop confirms exchanges only. Record the unanswered shipping question without exposing the customer name.

<!-- /task-install -->

## Offline trial

Use Python 3.9 or later. The default run uses bundled fixtures. Merging identical snapshots leaves only the header in new.csv.

```sh
python3 -m pip install git+https://github.com/onefeedapi/douyin-comment-inbox.git
douyin-comment-inbox
sample="$HOME/.onefeedapi-examples/douyin-comment-inbox/demo/results.csv"
douyin-comment-inbox --merge "$sample" "$sample" --out merged-demo
```

## Opt-in live query

Replace 视频数字 ID / numeric video ID with the public identifier. Set ONEFEED_API_KEY privately. This requests at most one page. An empty page may be billed.

```sh
echo '{"id":"视频数字 ID / numeric video ID"}' > source.json
douyin-comment-inbox --live --input source.json --steps 1 --budget 0.002 --run snapshot01
```

The USD budget covers the entire run. Resume with the same name and a higher total ceiling if needed. Check billing before retrying expired or uncertain requests. Use a new name for a fresh snapshot. Merge older then newer into a fresh folder. Missing rows are retained. Use authorized public data only.
