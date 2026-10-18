//! Connector stub: NOAA Atlas 14 Precipitation Frequency Data Server (Hydrometeorological Design Studies Center).
//!
//! Feeds load-condition (design-storm). Returns Precipitation depth or intensity by duration and average recurrence interval at a point, with confidence bounds.
//! Declared at bootstrap and not built: there is no implementation of [`Source`] yet.

/// One record as the source reports it, before any mapping to corpus nodes.
#[derive(Debug, Clone, PartialEq)]
pub struct PrecipitationFrequency {
    pub lat: f64,
    pub lon: f64,
    pub duration_minutes: u32,
    pub recurrence_years: u16,
    pub depth_mm: f64,
    pub lower_90_mm: f64,
    pub upper_90_mm: f64,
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
    fn fetch(
        &self,
        query: &Self::Query,
        mode: Mode,
    ) -> Result<Vec<PrecipitationFrequency>, Self::Error>;
}
