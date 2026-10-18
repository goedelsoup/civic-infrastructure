# Parameter

A parameter is one published value of one model's parameter: a point value, a range or a distribution, with its unit exactly as the source states it (`dimensionless`, or `unstated` where the source gives none) and the standing of the sentence that states it. Units are never converted. The shape is shared with the sibling corpora behind city-engine (decision [`parameter-class`](../../decisions/parameter-class.yml)); `valid_over` is this corpus's one addition. The model's `formulation` is the prose of record, and a parameter node that disagrees with it is the node's defect.

Files are named `<model-stem>-<symbol>.yml`, with `-<set>` added when a model has several published sets.

Class definition: [parameter.ont.yml](../parameter.ont.yml).
