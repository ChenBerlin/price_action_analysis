-- Initialize PA candidate pool table
CREATE TABLE IF NOT EXISTS pa_candidates_daily (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    trading_date DATE NOT NULL,
    ticker VARCHAR(16) NOT NULL,
    score DECIMAL(10, 4) NOT NULL DEFAULT 0,
    rank_no INT NULL,
    reason_summary VARCHAR(512) NULL,
    metadata JSON NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uk_pa_candidates_daily_date_ticker (trading_date, ticker),
    KEY idx_pa_candidates_daily_date_score (trading_date, score)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
