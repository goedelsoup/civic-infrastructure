//! Connector stub: US Bureau of Labor Statistics, Producer Price Index and construction input price series (BLS Public Data API).
//!
//! Feeds catalog price-index entries read by the price-year-conversion calculator; never a corpus node. Returns Monthly and annual index values for a named series, with the series' base period.
//! Declared at bootstrap and not built: there is no implementation of [`Source`] yet.

/// One record as the source reports it, before any mapping to corpus nodes.
#[derive(Debug, Clone, PartialEq)]
pub struct IndexObservation {
    pub series_id: String,
    pub year: u16,
    pub period: String,
    pub value: f64,
    pub base_period: String,
}

/// Where records come from: the live source, or committed fixtures in offline mode.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Mode {
    Live,
    Offline,
}

/// The retrieval interface every implementation of this connector provides.
pub trait Source {
    type Query;
    type Error: std::error::Error;

    /// Fetch the records matching `query`, from the live source or from fixtures.
    fn fetch(&self, query: &Self::Query, mode: Mode) -> Result<Vec<IndexObservation>, Self::Error>;
}
