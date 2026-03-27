-- Initialize daily recommendations table
CREATE TABLE IF NOT EXISTS daily_recommendations (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(64) NOT NULL,
    trading_date DATE NOT NULL,
    ticker VARCHAR(16) NOT NULL,
    recommendation_type VARCHAR(32) NOT NULL DEFAULT 'watch',
    confidence_score DECIMAL(10, 4) NULL,
    rationale TEXT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uk_daily_recommendations_user_date_ticker (user_id, trading_date, ticker),
    KEY idx_daily_recommendations_user_id (user_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
