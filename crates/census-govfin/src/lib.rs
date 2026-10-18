//! Connector stub: US Census Bureau, Annual Survey of State and Local Government Finances.
//!
//! Feeds revenue-instrument, finding. Returns Revenue by source (taxes, charges, utility revenue, intergovernmental) by government unit and fiscal year.
//! Declared at bootstrap and not built: there is no implementation of [`Source`] yet.

/// One record as the source reports it, before any mapping to corpus nodes.
#[derive(Debug, Clone, PartialEq)]
pub struct RevenueRecord {
    pub government_id: String,
    pub fiscal_year: u16,
    pub source_code: String,
    pub amount_thousands_usd: f64,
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
    fn fetch(&self, query: &Self::Query, mode: Mode) -> Result<Vec<RevenueRecord>, Self::Error>;
}
