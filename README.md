# 言签

言签（`yanxu-jwt`）是纯言序的 JWT 库，专注于可审计的 HS256 签发与验证。它自行实现任意字节的无填充 URL Base64，使用标准库 HMAC-SHA-256 与恒时比较，并固定算法以避免 `none` 与算法混淆。

## 安装

使用言包添加到当前项目：

```sh
yanbao add 言签 --git https://github.com/yanxulang/yanxu-jwt.git --version '^0.1'
```

```yanxu
引「包:言签」为 言签；

定 密钥 为「0123456789abcdef0123456789abcdef」；
定 令牌 为 言签.签发标准（{「role」：「admin」}，密钥，{
    「当前秒」：1700000000，「有效秒」：900，「iss」：「服务」，「aud」：「前端」
}）；
定 声明 为 言签.验证配置（令牌，密钥，{「当前秒」：1700000100，「签发者」：「服务」，「受众」：「前端」}）；
```

安全默认值：密钥至少 32 字节、令牌最多 32768 字符、固定 `HS256`、拒绝 `crit`、签名恒时比较、严格检查 `exp/nbf/iat`。`解析未验证` 只供诊断，绝不能用于授权。

```sh
yanxu 查 src/言签.yx
yanxu 试 tests
yanxu 字节 tests/签发验证.yx
```

公共接口与配置项见 [docs/API.md](docs/API.md)，安全说明见 [docs/安全.md](docs/安全.md)。本项目采用 MIT 许可证。
