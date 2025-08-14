# GitOps Platform Baseline (Argo CD + Terraform + Helm)

This repo is a beginner-friendly starter that demonstrates **GitOps**: push to GitHub → CI builds/pushes the image to **GHCR** → commits the new tag into the Helm chart → **Argo CD** auto-syncs to Kubernetes.

> In one line: **Click merge, your app auto-deploys.**

## Repo layout
- `demo-app/` — tiny Python API you can edit
- `helm/chart/` — Helm chart to deploy the app
- `argo/application.yaml` — Argo CD Application pointing back to this repo
- `infra/terraform/` — Terraform to install Argo CD and create namespaces
- `.github/workflows/ci.yml` — CI that builds/pushes to GHCR and updates the Helm chart

## Prereqs
- GitHub account
- Docker Desktop (or Docker Engine)
- `git`, `kubectl`, `helm`, `terraform`, `kind`
- macOS: `brew install git kubectl helm terraform kind`
- Windows (PowerShell, use winget): `winget install Git.Git`, `winget install Kubernetes.kubectl`, `winget install Helm.Helm`, `winget install Hashicorp.Terraform`, `winget install kind.Kind`

## Quick Start

### 1) Create your GitHub repo
1. Create a **public** repo (recommended) named `gitops-argo-helm-terraform-starter`.
2. Locally:
   ```bash
   git init
   git remote add origin https://github.com/YOUR_GH_USERNAME/gitops-argo-helm-terraform-starter.git
   git add .
   git commit -m "init"
   git branch -M main
   git push -u origin main
   ```

### 2) Enable GitHub Actions & Packages
- In your repo → **Settings → Actions → General** → Workflow permissions: **Read and write permissions** → Save.
- **Settings → Packages**: ensure your org/repo can publish to **GHCR**. (Default should work.)

> The first push triggers the CI: it builds the image, pushes to GHCR, and updates your Helm `values.yaml` with an image tag. Wait for it to finish (1–3 minutes).

### 3) Start a local Kubernetes (kind)
```bash
kind create cluster --name gitops-demo
kubectl cluster-info
```

### 4) Install Argo CD + namespaces with Terraform
```bash
cd infra/terraform
terraform init
terraform apply -auto-approve
```
This installs Argo CD to `argocd` namespace and creates a `demo` namespace.

### 5) (Optional) Open Argo CD UI
```bash
kubectl -n argocd get pods
kubectl -n argocd port-forward svc/argocd-server 8080:443
# Get admin password:
kubectl -n argocd get secret argocd-initial-admin-secret -o jsonpath="{.data.password}" | base64 -d; echo
```
Open https://localhost:8080 (ignore certificate warning) and login as `admin` with the password above.

### 6) Register your app with Argo CD
Edit `argo/application.yaml` and set your GitHub URL:
```
repoURL: https://github.com/YOUR_GH_USERNAME/gitops-argo-helm-terraform-starter
```
Then:
```bash
kubectl apply -f ../../argo/application.yaml
```
Argo CD will sync the Helm chart from your repo into the `demo` namespace.

### 7) See the app
Forward the service and open it:
```bash
kubectl -n demo get pods,svc
kubectl -n demo port-forward svc/demo-app 8000:80
```
Visit http://localhost:8000 . You should see JSON with version info.

### 8) Make a change and watch GitOps
Edit `demo-app/app.py` (change the greeting), commit and push to `main`:
```bash
git add .
git commit -m "change greeting"
git push
```
GitHub Actions will build a new image and bump the Helm chart tag. Argo CD detects the repo change and auto-deploys. Refresh the page to see the new response.

---

## Common Gotchas
- If your **GHCR package is private**, either make it public or create an imagePullSecret and wire it into the chart.
- If Argo CD doesn’t auto-sync, check **Argo CD → Applications → demo-app** for errors.
- If CI can’t push to GHCR, re-check **Settings → Actions → Workflow permissions** and ensure the job uses `GITHUB_TOKEN` with `packages: write`.

## Clean up
```bash
kind delete cluster --name gitops-demo
```

## What this demonstrates (keywords for your resume)
GitOps • Kubernetes • Helm • Terraform • Argo CD • GHCR • CI/CD • IaC • Developer Experience • Platform Engineering
