# tvbox-wex

上游第三方 TVBox / 影视仓配置的自动镜像仓库。

## 订阅地址（TVBox / 影视仓中添加）

- jsDelivr：`https://cdn.jsdelivr.net/gh/Anunnaki00/tvbox-wex@main/config.json`
- raw：`https://raw.githubusercontent.com/Anunnaki00/tvbox-wex/main/config.json`

## 产物

- `config.json`：由 Actions 定时从上游拉取并原样回存的配置，含爬虫站点、直播源、解析器与 spider 规则。

## 自动更新

- 工作流 `.github/workflows/update-config.yml` 每天定时拉取上游 `https://9280.kstore.vip/newwex.json`；
- 校验为合法 JSON 且站点列表非空后才覆盖 `config.json`；拉取失败或配置异常时保留仓库现有版本，不覆盖；
- 也可在 Actions 页面手动触发 `sync-config`。

## 说明与免责

- 本仓库仅做配置托管与同步，站点、线路、解析器、spider jar 及其对应规则均来自上游第三方；
- 内容可用性、合规性由上游负责，本仓库不对任何站点内容做保证，仅供个人学习与自用，请遵守当地法律法规。
