# 数据说明

所有数据均为合成资料。每张表的首行为字段名。

币资产身份为网络加币种。已确认账单在多笔有效付款足额后可发货。已存在的替补入款必须与旧款同网络同资产且同付款人，且在新款首次见到时仍未过所分配账单的报价截止，不能只凭替补引用继承旧款时间。已失效旧款的历史取证不删除。超额或无合法引用的金额挂在付款人名下。退款按受理时原已付本币比例确定各来源份额，按原报价换算到币，四舍五入保留两位。四舍五入产生的本币小额余数由排序靠后的供款处理，若后到支付失效，未提交分量待差额核对，不能挪给其他钱包。协议按账单创建时间适用，手续费和留存均按账单本币金额计算。留存发生后先可用于本商户原单退款，其后才从同商户未受理的结算余额划占，不能从银行在途金额扣。留存期限自首份有效付足时间按整日计算，受争议金额不释放。已发且未回执的退款不得再发。

## merchant_terms

- `merchant` 商户
- `contract` 协议版
- `active` 生效 UTC
- `fee_bps` 收单费率基点
- `reserve_bps` 风险留存基点
- `hold_days` 留存解锁天数
- `cash_ccy` 本币

## invoices

- `invoice` 账单
- `merchant` 商户
- `created` UTC
- `quote_expires` UTC，含截止
- `value` 本币金额
- `options` 网络:币:原币兑换一单位本币所需资产

## wallet_credit

- `credit` 入款标识
- `network` 所属网络
- `asset` 资产
- `from_wallet` 原始发出钱包
- `seen` 首次见到 UTC
- `units` 该笔原币数
- `references` 各账单分配以及原币数量
- `replaces` 确认服务声明的替补入款

## confirmation

- `evt` 确认服务报文
- `credit` 币账通知号
- `at` UTC 到达
- `state` seen、final 或 invalid

## refund_requests

- `refund` 运营受理号
- `invoice` 账单
- `at` UTC
- `value` 本币申请额

## payouts

- `fact` 清算事实
- `at` UTC
- `owner` 商户或原钱包
- `ref` 付款号
- `context` 商户批号或退款编号
- `asset` 外部付款币种
- `units` 实付单位
- `kind` send、paid 或 rejected
- `network` 退币回报所在网络，银行汇出留空
