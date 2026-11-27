// Config for `make changelog` (conventional-changelog-cli, see refrences/notes.md).
// Sections follow the commit types in use. The version header comes from
// .changelog-package.json, a semver pre-release ("2.0.0-unreleased") because
// there are no release tags yet; v2-preregistered marks the pre-registration,
// not a release.
const types = [
  { type: "feat", section: "Features" },
  { type: "fix", section: "Bug Fixes" },
  { type: "refactor", section: "Refactoring" },
  { type: "test", section: "Tests" },
  { type: "docs", section: "Documentation" },
  { type: "build", section: "Build System" },
  { type: "ci", section: "Continuous Integration" },
  { type: "style", section: "Style" },
  { type: "chore", section: "Chores" },
];

module.exports = {
  options: { preset: { name: "conventionalcommits", types } },
};
