//! Connector stub: US Energy Information Administration, Form 861 (Annual Electric Power Industry Report) reliability tables.
//!
//! Feeds finding, service-level-measure. Returns SAIDI and SAIFI by utility and year, with and without major event days, as reported under IEEE 1366.
//! Declared at bootstrap and not built: there is no implementation of [`Source`] yet.

/// One record as the source reports it, before any mapping to corpus nodes.
#[derive(Debug, Clone, PartialEq)]
pub struct ReliabilityRecord {
    pub utility_id: String,
    pub year: u16,
    pub saidi_minutes_with_med: Option<f64>,
    pub saidi_minutes_without_med: Option<f64>,
    pub saifi_with_med: Option<f64>,
    pub saifi_without_med: Option<f64>,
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
    fn fetch(&self, query: &Self::Query, mode: Mode)
        -> Result<Vec<ReliabilityRecord>, Self::Error>;
}
