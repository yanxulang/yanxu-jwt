# 贡献指南

## 改动原则

- 固定 HS256 算法，不根据不可信头部动态选择算法或密钥来源；
- 所有外部输入必须保留显式长度、数量、类型和安全整数边界；
- 新失败分支提供稳定`YANQIAN_*`代码和正常/边界/负面回归；
- 签名比较保持恒时，未知`kid`不得回退尝试其他密钥；
- 公开 API 同步 README、API、指南、兼容性、安全模型和更新记录；
- 每个独立可验证改动使用一个自然、专业的提交。

## 本地门禁

从包含本仓库和言序源码的总工作区根目录运行：

```sh
yanxu-language-new/target/debug/yanxu 查 yanxu-libraries-workspace/repos/yanxu-jwt/src/言签.yx
yanxu-language-new/target/debug/yanxu 试 yanxu-libraries-workspace/repos/yanxu-jwt/tests --json
yanxu-language-new/target/debug/yanxu 兼容 yanxu-libraries-workspace/repos/yanxu-jwt/tests --json
yanxu-language-new/target/debug/yanxu 编 yanxu-libraries-workspace/repos/yanxu-jwt -o /tmp/yanxu-jwt.yxb --release
```

逐个静态检查并用树解释器与`字节`VM执行`tests/`和`examples/`。当前工具链的
基准门禁使用显式预算：

```sh
yanxu-language-new/target/debug/yanxu --max-steps 10000000 yanxu-libraries-workspace/repos/yanxu-jwt/benchmarks/签发验证.yx
yanxu-language-new/target/debug/yanxu --max-steps 10000000 字节 yanxu-libraries-workspace/repos/yanxu-jwt/benchmarks/签发验证.yx
```

互操作测试先运行`integration/互操作.yx`产生向量，再交给
`integration/python_hs256.py`独立验算；CI 脚本是权威命令来源。发布改动还必须用
最低言序 1.1.6 重复库、规格、示例和包锁门禁。

## 测试要求

签发或验证改动至少覆盖合法值、边界值、错误类型、超限输入、篡改签名和稳定错误
代码。日期改动须覆盖安全整数边界、溢出、`exp == 当前秒`、宽限和声明顺序。
密钥轮换须覆盖缺失、未知、非法和错误选中`kid`，并证明不尝试其他密钥。

## Pull Request

说明公开 API、错误代码、兼容性、安全边界、测试命令和迁移方式。不得提交真实密钥、
生产令牌、凭据、个人数据、构建二进制或临时测试输出。合并前要求最低/当前工具链、
树/VM、Python 互操作、跨平台、文档、包锁与发布构建全部通过。
