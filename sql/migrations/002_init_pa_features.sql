-- Initialize PA feature table
CREATE TABLE IF NOT EXISTS pa_features_daily (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    trading_date DATE NOT NULL,
    ticker VARCHAR(16) NOT NULL,
    feature_payload JSON NOT NULL,
    feature_version VARCHAR(32) NOT NULL DEFAULT 'v0_stub',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uk_pa_features_daily_date_ticker_version (trading_date, ticker, feature_version),
    KEY idx_pa_features_daily_ticker (ticker)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
