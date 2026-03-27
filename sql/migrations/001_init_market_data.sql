-- Initialize market data table (A-share daily OHLCV snapshot)
CREATE TABLE IF NOT EXISTS market_data_daily (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    trading_date DATE NOT NULL,
    ticker VARCHAR(16) NOT NULL,
    open_price DECIMAL(12, 4) NULL,
    high_price DECIMAL(12, 4) NULL,
    low_price DECIMAL(12, 4) NULL,
    close_price DECIMAL(12, 4) NULL,
    volume BIGINT NULL,
    amount DECIMAL(20, 2) NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uk_market_data_daily_date_ticker (trading_date, ticker),
    KEY idx_market_data_daily_ticker (ticker)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
