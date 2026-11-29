"""Clustering Service - RFM Analysis (no K-Means)

Phân tích RFM cho khách hàng để tính điểm tương thích,
không sử dụng thuật toán phân cụm K-Means.
"""

import numpy as np
import pandas as pd
import logging
from typing import Dict, List, Optional
from dataclasses import dataclass

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class ClusterResult:
    """Kết quả phân tích RFM"""
    user_id: str
    rfm_score: float
    r_score: int
    f_score: int
    m_score: int


class RFMAnalyzer:
    """RFM Analysis Engine

    Tính toán R (Recency), F (Frequency), M (Monetary) cho từng khách hàng
    """

    def __init__(self):
        self.rfm_columns = ['recency', 'frequency', 'monetary']

    def calculate_rfm(self, orders_df: pd.DataFrame) -> pd.DataFrame:
        """Tính toán RFM từ dữ liệu đơn hàng

        Args:
            orders_df: DataFrame với các cột [user_id, total_amount, created_at]

        Returns:
            DataFrame với các cột [user_id, recency, frequency, monetary]
        """
        logger.info("Calculating RFM metrics...")

        # Chuyển đổi created_at sang datetime
        orders_df['created_at'] = pd.to_datetime(orders_df['created_at'])
        now = orders_df['created_at'].max()

        # Tính RFM cho từng khách hàng
        rfm = orders_df.groupby('user_id').agg({
            'created_at': lambda x: (now - x.max()).days,  # Recency
            'user_id': 'count',  # Frequency
            'total_amount': 'sum',  # Monetary
        }).rename(columns={
            'created_at': 'recency',
            'user_id': 'frequency',
            'total_amount': 'monetary',
        }).reset_index()

        logger.info(f"RFM calculated for {len(rfm)} customers")
        return rfm

    def assign_rfm_scores(self, rfm_df: pd.DataFrame) -> pd.DataFrame:
        """Gán điểm RFM (1-5) cho từng khách hàng

        Args:
            rfm_df: DataFrame RFM

        Returns:
            DataFrame với điểm RFM đã được chuẩn hóa
        """
        logger.info("Assigning RFM scores (1-5)...")

        # Recency: thấp hơn = tốt hơn (mua gần đây)
        rfm_df['r_score'] = pd.qcut(
            rfm_df['recency'].rank(method='first'),
            q=5,
            labels=[5, 4, 3, 2, 1]
        ).astype(int)

        # Frequency: cao hơn = tốt hơn
        rfm_df['f_score'] = pd.qcut(
            rfm_df['frequency'].rank(method='first'),
            q=5,
            labels=[1, 2, 3, 4, 5]
        ).astype(int)

        # Monetary: cao hơn = tốt hơn
        rfm_df['m_score'] = pd.qcut(
            rfm_df['monetary'].rank(method='first'),
            q=5,
            labels=[1, 2, 3, 4, 5]
        ).astype(int)

        # RFM tổng hợp
        rfm_df['rfm_score'] = (
            rfm_df['r_score']
            + rfm_df['f_score']
            + rfm_df['m_score']
        )

        return rfm_df


def calculate_rfm_score(rfm_row: pd.Series) -> float:
    """Tính tổng điểm RFM cho một hàng dữ liệu

    Args:
        rfm_row: Một hàng dữ liệu RFM

    Returns:
        Tổng điểm RFM
    """
    return rfm_row['r_score'] + rfm_row['f_score'] + rfm_row['m_score']