# ResearchAgent 实验结果核查工具

按照 `demo.csv` 的格式，为每个模型和随机种子各提供一条验证集和测试集终点误差（FDE）记录。工具会拒绝重复记录、数据不完整的实验和随机种子不一致的对比。按验证集平均 FDE 从低到高选择模型，并列时按模型名称的字母顺序选择。若测试集上有其他模型超过选中的模型，工具会提示排名反转。示例使用合成数据。

## 运行方法（Python 3.10 及以上版本）

```sh
python audit.py demo.csv
```

## 示例输出

```text
Selected by validation FDE: ridge (2 seeds)
mlp: val 24.00, test 24.00
Rank reversal against mlp on test
ridge: val 22.00, test 26.00
```
