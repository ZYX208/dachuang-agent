-- 第 15 周：小账号测试表与基础增删改查演练
-- 用法：psql -U postgres -d media_agent_db -f backend/db/001_init_test.sql
-- 说明：本周只验证“能建、能写、能查、能改”，第 2 周起由 Alembic 迁移接管正式表结构。
-- 脚本可重复执行：开头先删表，重复运行不会报错。

\set ON_ERROR_STOP on   #如果是在DBeavor中运行，这行要去掉
SET client_encoding TO 'UTF8';

DROP TABLE IF EXISTS test_accounts;

CREATE TABLE test_accounts (
    id           BIGSERIAL PRIMARY KEY,
    account_name VARCHAR(60)  NOT NULL UNIQUE,
    platform     VARCHAR(20)  NOT NULL DEFAULT 'douyin',
    status       VARCHAR(20)  NOT NULL DEFAULT 'active'
                 CHECK (status IN ('active', 'paused', 'revoked')),
    note         TEXT,
    created_at   TIMESTAMPTZ  NOT NULL DEFAULT now(),
    updated_at   TIMESTAMPTZ  NOT NULL DEFAULT now()
);

COMMENT ON TABLE  test_accounts          IS '第15周测试用小账号表，仅用于环境与 CRUD 验证';
COMMENT ON COLUMN test_accounts.status   IS 'active 授权有效 / paused 暂停 / revoked 已撤销';
COMMENT ON COLUMN test_accounts.platform IS 'douyin / xiaohongshu / weibo，本周自由填写';

-- ① 插入三行
INSERT INTO test_accounts (account_name, platform, note) VALUES
    ('test_shop_01', 'douyin',      '第15周建表验证-1'),
    ('test_shop_02', 'xiaohongshu', '第15周建表验证-2'),
    ('test_shop_03', 'douyin',      '第15周建表验证-3');

-- ② 查询全表（观察默认值 created_at / status）
SELECT id, account_name, platform, status, created_at
FROM test_accounts
ORDER BY id;

-- ③ 条件过滤 + 排序（第 16 周多条件查询的预热）
SELECT account_name, platform
FROM test_accounts
WHERE platform = 'douyin' AND status = 'active'
ORDER BY account_name;

-- ④ 更新一行（只应影响 1 行）
UPDATE test_accounts
SET status = 'paused', updated_at = now()
WHERE account_name = 'test_shop_02';

-- ⑤ 删除一行（只应影响 1 行，演练后保留 2 行数据）
DELETE FROM test_accounts WHERE account_name = 'test_shop_03';

-- ⑥ 复核最终状态
SELECT * FROM test_accounts ORDER BY id;
