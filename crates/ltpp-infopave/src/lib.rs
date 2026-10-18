//! Connector stub: FHWA Long-Term Pavement Performance program, InfoPave data portal.
//!
//! Feeds finding, model. Returns Pavement section distress, roughness (IRI), deflection and traffic observations over time.
//! Declared at bootstrap and not built: there is no implementation of [`Source`] yet.

/// One record as the source reports it, before any mapping to corpus nodes.
#[derive(Debug, Clone, PartialEq)]
pub struct SectionObservation {
    pub section_id: String,
    pub survey_date: String,
    pub iri_m_per_km: Option<f64>,
    pub fatigue_cracking_m2: Option<f64>,
    pub rut_depth_mm: Option<f64>,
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
    ) -> Result<Vec<SectionObservation>, Self::Error>;
}
