-- Initialize daily_market_data table for first real vertical slice
CREATE TABLE IF NOT EXISTS daily_market_data (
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
    UNIQUE KEY uk_daily_market_data_date_ticker (trading_date, ticker),
    KEY idx_daily_market_data_ticker (ticker)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
