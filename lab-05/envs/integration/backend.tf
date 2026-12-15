terraform {
  backend "http" {
    key            = "lab-05-integration"
    address        = "https://grizik.tech/tfstate/alienmasterr/lab-05"
    lock_address   = "https://grizik.tech/tfstate/alienmasterr/lab-05/lock"
    unlock_address = "https://grizik.tech/tfstate/alienmasterr/lab-05/lock"
    lock_method    = "POST"
    unlock_method  = "DELETE"
    retry_wait_min = 5
  }
}