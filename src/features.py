"""Feature engineering for customer segmentation (RFM)."""
import pandas as pd


def build_rfm(transactions: pd.DataFrame, reference_date=None) -> pd.DataFrame:
    """Build Recency, Frequency and Monetary values for each customer.

    Parameters
    ----------
    transactions : DataFrame
        Cleaned transactions with the columns customer_id, invoice,
        invoicedate, quantity and price.
    reference_date : Timestamp, optional
        The day used to measure recency. By default it is the day after
        the last invoice date in the data.

    Returns
    -------
    DataFrame with one row per customer and the columns
    customer_id, recency, frequency, monetary.
    """
    # Rows without a customer id cannot be linked to a customer.
    data = transactions.dropna(subset=["customer_id"]).copy()
    data["revenue"] = data["quantity"] * data["price"]

    if reference_date is None:
        reference_date = data["invoicedate"].max() + pd.Timedelta(days=1)

    grouped = data.groupby("customer_id")
    rfm = pd.DataFrame(
        {
            "last_purchase": grouped["invoicedate"].max(),
            "frequency": grouped["invoice"].nunique(),
            "monetary": grouped["revenue"].sum(),
        }
    )
    rfm["recency"] = (reference_date - rfm["last_purchase"]).dt.days
    rfm = rfm.reset_index()
    rfm["customer_id"] = rfm["customer_id"].astype(int)

    return rfm[["customer_id", "recency", "frequency", "monetary"]]
